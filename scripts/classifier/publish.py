#!/usr/bin/env python3
"""Publish only accepted records, in a private Git workspace based on the verified remote."""

import argparse
import fcntl
import json
import os
import re
import sqlite3
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import classify
from catalogue import ROOT, SEED, SLUGS, Hold, files_for, records, render, require

DATA = ROOT / "target/classifier"
DEST = "https://github.com/Angroys/mac-on-blood.git"
REPO = "Angroys/mac-on-blood"
BASE = "a9d3cac15d36ca8abc94f14a3181aa79d5970431"
RELEASE = "blood-filtered-20261228"
MARKER = "<!-- accepted-blood-projects -->"


def git(directory, *args, data=None):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_NO_REPLACE_OBJECTS": "1"}
    result = subprocess.run(
        ["git", *args],
        cwd=directory,
        env=env,
        text=True,
        input=data,
        capture_output=True,
        timeout=100,
        check=False,
    )
    if result.returncode:
        if "GH013" in result.stderr and "pull request" in result.stderr:
            raise Hold("GH013: GitHub requires a pull request for main")
        raise Hold(
            "Git " + args[0] + " failed. Will retry without overwriting remote changes."
        )
    return result.stdout.strip()


def remote(branch):
    require(re.fullmatch("blood-filtered-[0-9a-f]{8,40}", branch))
    refs = {}
    for line in git(
        ROOT, "ls-remote", "--heads", DEST, "refs/heads/main", "refs/heads/" + branch
    ).splitlines():
        oid, ref = line.split()
        require(re.fullmatch("[0-9a-f]{40}", oid))
        refs[ref.removeprefix("refs/heads/")] = oid
    require("main" in refs, "Cannot verify main")
    return refs["main"], refs.get(branch)


def read_git(root, tip, filename):
    return git(root, "show", tip + ":" + filename) + "\n"


def checkout(root, source, tip):
    require(re.fullmatch("[0-9a-f]{40}", tip))
    git(root, "init", "--quiet")
    git(root, "fetch", "--no-tags", "--no-recurse-submodules", "--depth=1", source, tip)
    require(git(root, "rev-parse", "FETCH_HEAD") == tip)
    git(root, "update-ref", "HEAD", tip)
    git(root, "read-tree", tip)
    # Do not execute fetched scripts or check out unrelated files or submodules.
    paths = git(
        root, "ls-tree", "-r", "--name-only", tip, "libraries/topics"
    ).splitlines()
    unified = bool(git(root, "ls-tree", "--name-only", tip, "projects/README.md"))
    files = files_for(unified)
    if not unified:
        files.append("apps/README.md")
    for name in files + ["libraries/README.md"] + paths:
        require(
            name in files
            or name == "libraries/README.md"
            or re.fullmatch("libraries/topics/[A-Za-z0-9_-]+[.]md", name)
        )
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(
            subprocess.run(
                ["git", "show", tip + ":" + name],
                cwd=root,
                capture_output=True,
                check=True,
                timeout=15,
            ).stdout
        )
    terms = (
        Path(git(ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        / "info/personal-terms"
    )
    if terms.is_file():
        (root / ".git/info/personal-terms").symlink_to(terms)


def git_catalogue(tip):
    if tip in (BASE, SEED):
        return records(read_git(ROOT, tip, "graph/catalogue.tsv"))
    with tempfile.TemporaryDirectory(dir=DATA) as tmp:
        git(tmp, "init", "--quiet")
        git(
            tmp, "fetch", "--no-tags", "--no-recurse-submodules", "--depth=1", DEST, tip
        )
        return records(read_git(tmp, tip, "graph/catalogue.tsv"))


def repo_set(catalogue):
    return {u.removeprefix("https://github.com/") for u in catalogue}


def eligible(directory):
    db = sqlite3.connect((directory / "queue.sqlite").as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    try:
        approved = {}
        for row in db.execute(
            "select * from queue where bucket='accepted' and status='done' and decision='blood' and probability>0.5 and probability<=1 and category='project' and flag=''"
        ):
            evidence = json.loads(row["evidence"])
            repo = row["repo"]
            if (
                repo == classify.name(repo) == evidence.get("repo")
                and repo
                and row["topic"] in classify.TOPICS
                and evidence.get("blood_files") == "3+"
                and evidence.get("description")
                and not evidence.get("previous_filter")
            ):
                approved[repo] = (row["topic"], evidence)
        return approved
    finally:
        db.close()


def resolve(repo):
    require(repo == classify.name(repo) and repo)
    result = subprocess.run(
        [
            "git",
            "-c",
            "credential.helper=",
            "ls-remote",
            "--exit-code",
            "https://github.com/" + repo + ".git",
            "HEAD",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_ASKPASS": "/bin/false"},
        timeout=20,
        check=False,
    )
    match = re.fullmatch("([a-f0-9]{40}|[a-f0-9]{64})\\s+HEAD", result.stdout.strip())
    return match[1] if result.returncode == 0 and match else None


def candidates(approved, listed, metadata):
    batch = {}
    for repo in sorted(approved.keys() - listed):
        topic, evidence = approved[repo]
        meta = metadata.get(repo)
        if not meta or meta.get("description", "")[:300] != evidence["description"]:
            continue
        kind = meta["kind"]
        licence = meta["license"]
        if (
            not licence
            or not meta["stars"].isdigit()
            or kind not in ("app", "cli", "lib", "daemon", "other")
        ):
            continue
        if licence in ("NOASSERTION", "see repo"):
            licence = "see repository"
        if not re.fullmatch("[A-Za-z0-9. +_-]{1,50}", licence):
            continue
        description = re.sub(r"[\x00-\x1f<>|\[\]`\\]", " ", evidence["description"])
        description = " ".join(description.split())
        if not description:
            continue
        try:
            sha = resolve(repo)
        except subprocess.TimeoutExpired:
            continue
        if sha:
            batch[repo] = {
                "topic": topic,
                "kind": {"lib": "library", "daemon": "server"}.get(kind, kind),
                "license": licence,
                "stars": meta["stars"],
                "description": description,
                "sha": sha,
            }
        if len(batch) >= 12:
            break
    return batch


def guard(root, *args):
    subprocess.run(
        [str(ROOT / "scripts/guard.sh"), *args],
        cwd=root,
        capture_output=True,
        timeout=90,
        check=True,
    )


def build(root, parent, batch):
    require(git(root, "rev-parse", "HEAD") == parent and batch)
    pins = render(root, batch)
    files = files_for((root / "projects/README.md").is_file())
    git(root, "add", "--", *files)
    if pins:
        git(
            root,
            "update-index",
            "--add",
            "--index-info",
            data="".join(f"160000 {sha}\t{path}\n" for path, sha in pins.items()),
        )
    changed = set(git(root, "diff", "--cached", "--name-only", parent).splitlines())
    require(
        changed <= set(files) | set(pins) and pins.keys() <= changed,
        "Unexpected outgoing files",
    )
    require(not git(root, "diff", "--cached", "--name-only", "--diff-filter=D", parent))
    git(root, "diff", "--cached", "--check")
    guard(root, "staged")
    git(
        root,
        "-c",
        "user.name=Angroys",
        "-c",
        "user.email=Angroys@users.noreply.github.com",
        "commit",
        "-q",
        "-m",
        f"Index {len(batch)} newly accepted Blood project(s)",
    )
    tip = git(root, "rev-parse", "HEAD")
    require(git(root, "rev-parse", "HEAD^") == parent)
    guard(root, "range", parent + ".." + tip)
    return tip


def save(folder, state):
    state["checked"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    temp = folder / "publication.tmp"
    temp.write_text(json.dumps(state, sort_keys=True))
    temp.replace(folder / "publication.json")


def active_branch(state, main, head):
    branch = state.get("name", RELEASE)
    expected = state.get("tip", SEED)
    pending = state.get("sending")
    if pending and head == pending:
        expected = pending
        state.update(tip=pending)
    if head != expected and head is not None:
        raise Hold("Release branch changed outside this pipeline")
    if head is None and main == state.get("base", BASE) and expected:
        raise Hold("Previous release branch is missing")
    return branch, expected


def gh_api(method, path, query="", **fields):
    command = ["gh", "api", "--hostname", "github.com", "--method", method]
    command.append(f"repos/{REPO}/{path}{query}")
    for key, value in fields.items():
        command += ["-f", f"{key}={value}"]
    result = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=90,
        check=False,
        env={
            **os.environ,
            "GH_PROMPT_DISABLED": "1",
            "GIT_TERMINAL_PROMPT": "0",
            "NO_COLOR": "1",
            "CLICOLOR": "0",
            "CLICOLOR_FORCE": "0",
            "FORCE_COLOR": "0",
        },
    )
    if result.returncode:
        raise Hold("GitHub request failed. Check permissions and branch rules.")
    text = re.sub(r"\x1b\[[0-9;]*m", "", result.stdout).strip()
    return json.loads(text) if text else {}


def contains(main, tip):
    with tempfile.TemporaryDirectory(dir=DATA) as tmp:
        git(tmp, "init", "--quiet")
        git(
            tmp,
            "fetch",
            "--no-tags",
            "--no-recurse-submodules",
            DEST,
            "refs/heads/main",
        )
        require(git(tmp, "rev-parse", "FETCH_HEAD") == main, "Main moved during merge check")
        git(tmp, "merge-base", "--is-ancestor", tip, main)


def check_pr(pr, branch, base, tip):
    require(
        pr.get("state") == "open"
        and not pr.get("draft")
        and pr.get("head", {}).get("repo", {}).get("full_name") == REPO
        and pr.get("base", {}).get("repo", {}).get("full_name") == REPO
        and pr.get("head", {}).get("ref") == branch
        and pr.get("base", {}).get("ref") == "main"
        and pr.get("head", {}).get("sha") == tip
        and pr.get("base", {}).get("sha") == base
        and MARKER in (pr.get("body") or ""),
        "Pull request needs manual review",
    )


def merge_protected(state, branch, base, tip, request=gh_api):
    """Open or reuse a pull request and merge it when GitHub reports a clean merge."""
    require(remote(branch) == (base, tip), "Release refs changed")
    query = f"?head=Angroys:{branch}&base=main&state=all"
    prs = request("GET", "pulls", query=query)
    require(isinstance(prs, list) and len(prs) <= 1, "Multiple matching pull requests")
    if prs:
        pr = prs[0]
        if pr.get("state") == "closed" and pr.get("merged_at"):
            main = remote(branch)[0]
            contains(main, tip)
            state.update(
                main=sorted(set(state["main"]) | set(state["branch"])),
                branch=[],
                status="Verified on main",
            )
            state.pop("protectedTip", None)
            return
    else:
        require(remote(branch) == (base, tip), "Release moved before opening PR")
        pr = request(
            "POST",
            "pulls",
            base="main",
            head=branch,
            title=f"Index {len(state['branch'])} accepted Blood projects",
            body=MARKER + "\n\nCatalogue additions from the accepted queue.",
        )
    check_pr(pr, branch, base, tip)
    number = int(pr["number"])
    state["pullRequest"] = number
    current = request("GET", f"pulls/{number}")
    check_pr(current, branch, base, tip)
    if current.get("mergeable") is not True or current.get("mergeable_state") != "clean":
        state["status"] = f"PR #{number} waiting for checks"
        return
    require(
        set(state["branch"]) <= eligible(DATA).keys(),
        "Candidate no longer approved",
    )
    require(remote(branch) == (base, tip), "Release moved before merge")
    result = request("PUT", f"pulls/{number}/merge", sha=tip, merge_method="merge")
    require(result.get("merged") is True and result.get("sha"), "Merge needs reconciliation")
    main = remote(branch)[0]
    require(main == result["sha"], "Cannot confirm main after merge")
    contains(main, tip)
    state.update(
        main=sorted(set(state["main"]) | set(state["branch"])),
        branch=[],
        status=f"Verified PR #{number} on main",
    )
    state.pop("protectedTip", None)


def promote(state, branch, base, tip):
    """Fast-forward main when allowed. Otherwise merge through a pull request."""
    require(remote(branch) == (base, tip), "Destination changed before merge")
    with tempfile.TemporaryDirectory(dir=DATA) as tmp:
        git(tmp, "init", "--quiet")
        git(
            tmp,
            "fetch",
            "--no-tags",
            "--no-recurse-submodules",
            DEST,
            "refs/heads/" + branch,
        )
        require(git(tmp, "rev-parse", "FETCH_HEAD") == tip, "Unexpected release commit")
        git(tmp, "merge-base", "--is-ancestor", base, tip)
        changed = git(tmp, "diff", "--name-only", base, tip).splitlines()
        unified = bool(git(tmp, "ls-tree", "--name-only", base, "projects/README.md"))
        files = files_for(unified)
        allowed_dirs = (
            {f"projects/{slug}" for slug in SLUGS.values()}
            if unified
            else {"ecosystem"}
        )
        for path in changed:
            if path in files:
                continue
            if tip == SEED and path == "graph/build.py":
                continue
            require(
                str(Path(path).parent) in allowed_dirs
                and re.fullmatch("[A-Za-z0-9_.-]+", Path(path).name)
                and git(tmp, "ls-tree", tip, "--", path).startswith("160000 "),
                "Unrelated change in release branch",
            )
        guard(tmp, "range", base + ".." + tip)
        require(
            set(state["branch"]) <= eligible(DATA).keys(),
            "Candidate no longer approved",
        )
        require(remote(branch) == (base, tip), "Remote changed during merge checks")
        try:
            git(tmp, "push", DEST, tip + ":refs/heads/main")
        except Hold as exc:
            if not str(exc).startswith("GH013"):
                raise
            state["protectedTip"] = tip
            merge_protected(state, branch, base, tip)
            return
        require(remote(branch)[0] == tip, "Cannot confirm main after fast-forward")
        state.update(
            main=sorted(set(state["main"]) | set(state["branch"])),
            branch=[],
            status="Verified on main",
        )
        state.pop("protectedTip", None)


def run(state, push, merge=False):
    branch = state.get("name", RELEASE)
    main, head = remote(branch)
    branch, expected = active_branch(state, main, head)
    approved = eligible(DATA)
    if state.get("verifiedMain") == main and "listedMain" in state:
        main_names = set(state["listedMain"])
    else:
        main_names = repo_set(git_catalogue(main))
        state.update(verifiedMain=main, listedMain=sorted(main_names))
    state["main"] = sorted(main_names & approved.keys())
    state["branch"] = []
    if expected:
        if state.get("verifiedBranch") == expected and "listedBranch" in state:
            listed = set(state["listedBranch"])
        else:
            listed = repo_set(git_catalogue(expected))
            state.update(verifiedBranch=expected, listedBranch=sorted(listed))
        if main != state.get("base", BASE):
            require(listed <= main_names, "Main changed before the release was merged")
            expected = None
        else:
            require(head == expected)
            require(
                main_names <= listed and (listed - main_names) <= approved.keys(),
                "Release contains an entry outside the accepted queue",
            )
            state["branch"] = sorted(listed - main_names)
    if not expected:
        branch = "blood-filtered-" + main[:16]
        if branch != state.get("name") or head:
            require(remote(branch) == (main, None), "New branch name is already in use")
        state.update(base=main, name=branch, tip=None)
        head = None
        listed = main_names
    state.pop("sending", None)
    state["status"] = "No new accepted projects"
    if approved.keys() - listed:
        source = (
            Path(
                git(ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir")
            ).parent
            / "community"
        )
        metadata = {
            classify.name(row["repo"]): row
            for row in classify.rows(source / "discovered.tsv")
        }
        batch = candidates(approved, listed, metadata)
        state["status"] = "Waiting for public repository or watcher metadata"
        if batch and push:
            parent = head or main
            with tempfile.TemporaryDirectory(dir=DATA) as tmp:
                root = Path(tmp)
                checkout(root, DEST, parent)
                tip = build(root, parent, batch)
                require(remote(branch) == (main, head), "Remote changed during build")
                latest = eligible(DATA)
                require(
                    all(
                        latest.get(k) == approved[k]
                        for k in set(batch) | set(state["branch"])
                    ),
                    "An approval changed before push",
                )
                state.update(
                    name=branch, base=main, sending=tip, status="Pushing checked batch"
                )
                save(DATA, state)
                git(root, "push", DEST, tip + ":refs/heads/" + branch)
                require(
                    remote(branch) == (main, tip), "Push result needs reconciliation"
                )
                state.update(
                    tip=tip, branch=sorted(set(state["branch"]) | batch.keys())
                )
                state.pop("sending", None)
                save(DATA, state)
                expected = tip
    if expected and state["branch"]:
        if push and merge:
            promote(state, branch, main, expected)
        elif expected == state.get("protectedTip", SEED):
            state["status"] = (
                "GH013: main requires a pull request. Awaiting authorization."
            )
        else:
            state["status"] = "Verified on release branch"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--push", action="store_true")
    parser.add_argument("--merge", action="store_true")
    args = parser.parse_args()
    os.umask(0o077)
    with (DATA / "publication.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        path = DATA / "publication.json"
        state = json.loads(path.read_text()) if path.exists() else {}
        try:
            run(state, args.push, args.merge)
        except Hold as exc:
            state["status"] = str(exc)
        except (
            OSError,
            subprocess.SubprocessError,
            sqlite3.Error,
            ValueError,
            KeyError,
        ) as exc:
            state["status"] = (
                f"Publication held ({type(exc).__name__}). Retrying on the next batch."
            )
        save(DATA, state)
        print(state["status"])


if __name__ == "__main__":
    main()
