"""Apply an accepted batch to the existing public topic pages and catalogue."""

import csv
import json
import re
import subprocess
from pathlib import Path

from classify import TOPICS, normalize

ROOT = Path(__file__).resolve().parents[2]
GRAPH = [
    "graph/README.md",
    "graph/catalogue.tsv",
    "graph/graph.json",
    "graph/labels.json",
    "docs/graph.html",
]
SEED = "28be7de308bc87d374a5488dd7b6ab503a8cfe5c"
SLUGS = {title: normalize(title).replace(" ", "-") for title in TOPICS}


def layout(unified):
    base = "projects" if unified else "ecosystem"
    prefix = base if unified else "ecosystem/topics"
    pages = ["README.md", f"{base}/README.md", "docs/index.html", "docs/llms.txt"]
    topics = {title: f"{prefix}/{slug}/README.md" for title, slug in SLUGS.items()}
    return base, pages, topics


def files_for(unified):
    _, pages, topics = layout(unified)
    return pages + list(topics.values()) + GRAPH + [".gitmodules"]


class Hold(Exception):
    """A check failed. Only pass fixed, non-sensitive messages here."""


def require(ok, reason="Catalogue consistency check failed"):
    if not ok:
        raise Hold(reason)


def replace(text, old, new):
    require(text.count(old) == 1, "Unexpected page layout")
    return text.replace(old, new)


def records(text):
    rows = list(csv.DictReader(text.splitlines(), delimiter="\t"))
    result = {r["url"].lower(): r for r in rows}
    require(len(rows) == len(result), "Duplicate catalogue entry")
    return result


def render(root, batch):
    """Return the exact gitlinks to stage. Work only on files in the isolated checkout."""
    unified = (root / "projects/README.md").is_file()
    base, pages, topics = layout(unified)
    files = {p: (root / p).read_text() for p in files_for(unified) if p not in GRAPH}
    old = records((root / "graph/catalogue.tsv").read_text())
    old_count = sum(r["area"] == base for r in old.values())
    pins = {}
    used = {
        path.lower()
        for path in re.findall(rf"(?m)^\s*path = {base}/(.+)$", files[".gitmodules"])
    }
    old_pins = len(used)
    if unified:
        used.update(f"{slug}/readme.md" for slug in SLUGS.values())
    else:
        used.update(["topics", "readme.md", "watcher.md"])
    by_topic = {key: [] for key in topics}
    for repo, item in sorted(batch.items()):
        require("https://github.com/" + repo not in old)
        sha = item["sha"]
        require(re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", sha))
        owner, project = repo.split("/")
        require(
            re.fullmatch(r"[a-z0-9][a-z0-9-]{0,38}/[a-z0-9_.-]{1,100}", repo)
            and project not in (".", "..", ".git")
        )
        folder = "link only (SHA-256)"
        require(item["topic"] in topics)
        prefix = SLUGS[item["topic"]] + "/" if unified else ""
        if len(sha) == 40:
            folder = next(
                (
                    x
                    for x in (
                        project,
                        owner + "-" + project,
                        owner + "-" + project + "-blood",
                    )
                    if not x.startswith((".", "-")) and prefix + x not in used
                ),
                None,
            )
            require(folder, "Submodule name collision")
            used.add(prefix + folder)
            key = f"{base}/{prefix}{folder}"
            pins[key] = sha
            files[".gitmodules"] += (
                f'[submodule "{key}"]\n\tpath = {key}\n\turl = https://github.com/{repo}.git\n\tupdate = none\n\tshallow = true\n'
            )
            folder = "`" + folder + "`"
        description = item["description"]
        require(description and not re.search(r"[\x00-\x1f<>|\[\]`\\]", description))
        require(item["kind"] in ("app", "other", "server", "library", "cli"))
        require(
            str(item["stars"]).isdigit()
            and re.fullmatch("[A-Za-z0-9. +_-]{1,50}", item["license"])
        )
        by_topic[item["topic"]].append(
            f"| [{repo}](https://github.com/{repo}) | {folder} | {description} | {item['kind']} | {item['stars']} | {item['license']} |"
        )
    main, eco, site, llms = pages
    total = old_count + len(batch)
    previous = sum(
        r["area"] == base and r["group"] == "New projects" for r in old.values()
    )
    added = previous + len(batch)
    for title, rows in by_topic.items():
        if not rows:
            continue
        path = topics[title]
        page = files[path]
        n = page.count("\n| [")
        m = re.search(r"^## New projects \((\d+)\)$", page, re.MULTILINE)
        require(m, "Missing new projects section")
        k = int(m[1])
        start = page.index("\n", page.index("| ---", m.end())) + 1
        existing = page[start:].split("\n\n", 1)[0].strip().splitlines()
        require(len(existing) == k)
        page = page[:start] + "\n".join(rows) + "\n" + page[start:]
        a = n + len(rows)
        b = k + len(rows)
        page = replace(page, f"# {title} ({n})", f"# {title} ({a})")
        files[path] = page.replace(
            f"New projects ({k})", f"New projects ({b})"
        ).replace(f"#new-projects-{k}", f"#new-projects-{b}")
        relative = path.removeprefix(base + "/")
        files[eco] = replace(
            files[eco],
            f"| [{title}]({relative}) | {n} | [{k}]({relative}#new-projects-{k}) |",
            f"| [{title}]({relative}) | {a} | [{b}]({relative}#new-projects-{b}) |",
        )
        for p in (main, llms):
            files[p] = replace(files[p], f"[{title} ({n})]", f"[{title} ({a})]")
        files[site] = replace(
            files[site],
            f'{path}#new-projects-{k}">{k} new',
            f'{path}#new-projects-{b}">{b} new',
        )
        files[site] = replace(
            files[site],
            f'{path}">{title}</a></h3><span class="eco-count">{n}<',
            f'{path}">{title}</a></h3><span class="eco-count">{a}<',
        )
    for path in pages:
        require(f"{old_count:,}" in files[path])
        files[path] = files[path].replace(f"{old_count:,}", f"{total:,}")
    files[main] = replace(
        files[main], f"including {previous} new", f"including {added} new"
    )
    if unified:
        files[main] = re.sub(
            r"^The .*? (?:adds|includes) [\d,]+ projects\. Each topic",
            f"The watcher list includes {added} projects. Each topic",
            files[main],
            flags=re.MULTILINE,
        )
        files[eco] = re.sub(
            r"to the [\d,]+ additions from the .*?watcher(?: update)?\.",
            f"to the {added} additions from the watcher.",
            files[eco],
        )
        community = sum(r["area"] == base and r["by"] == "other" for r in old.values())
        for path in (eco, site, llms):
            files[path] = files[path].replace(
                f"{community:,} community projects",
                f"{community + len(batch):,} community projects",
            )
    else:
        files[main] = re.sub(
            r"^The .*? update adds \d+ projects\. Each topic",
            f"The directory adds {added} projects to the original 858. Each topic",
            files[main],
            flags=re.MULTILINE,
        )
        files[main] = files[main].replace(
            f"The directory adds {previous} projects",
            f"The directory adds {added} projects",
        )
        files[eco] = re.sub(
            r"^The .*? adds \d+ projects to the original 858\.",
            f"The directory adds {added} projects to the original 858.",
            files[eco],
            flags=re.MULTILINE,
        )
    files[eco] = replace(
        files[eco],
        f"| Total | {total:,} | {previous} |",
        f"| Total | {total:,} | {added} |",
    )
    pin_count = old_pins + len(pins)
    files[eco] = replace(
        files[eco],
        f"{old_pins:,} projects are pinned as Git submodules. {old_count - old_pins} use",
        f"{pin_count:,} projects are pinned as Git submodules. {total - pin_count} use",
    )
    files[site] = (
        files[site]
        .replace("December 28, 2026 · ", "Since the original list · ")
        .replace(f"{previous} new projects", f"{added} new projects")
    )
    files[llms] = re.sub(
        r"^The .*? adds \d+ third-party projects\.",
        f"The directory adds {added} third-party projects.",
        files[llms],
        flags=re.MULTILINE,
    )
    for path, content in files.items():
        (root / path).write_text(content)
    # During the transition, use only our pinned local builder for old snapshots.
    # Never execute a script supplied by the publication checkout.
    builder = [str(ROOT / "graph/build.py")]
    if not unified:
        source = subprocess.check_output(
            ["git", "--no-replace-objects", "show", SEED + ":graph/build.py"],
            cwd=ROOT,
            text=True,
            timeout=15,
        )
        builder = ["-c", source]
    subprocess.run(
        ["/usr/bin/python3", *builder],
        cwd=root,
        check=True,
        capture_output=True,
        timeout=120,
    )
    new = records((root / "graph/catalogue.tsv").read_text())
    require(
        all(new.get(k) == v for k, v in old.items()), "Previous catalogue rows changed"
    )
    require(new.keys() - old.keys() == {"https://github.com/" + repo for repo in batch})
    graph = json.loads((root / "graph/graph.json").read_text())
    urls = [
        node["url"].lower() for node in graph["nodes"] if node.get("kind") == "project"
    ]
    require(len(urls) == len(new) and set(urls) == new.keys())
    summary = root / "graph/README.md"
    text = (
        summary.read_text()
        .replace(f"{len(old):,} projects", f"{len(new):,} projects")
        .replace(f"{old_count:,} project entries", f"{total:,} project entries")
        .replace(f"{old_count:,} ecosystem", f"{total:,} ecosystem")
    )
    summary.write_text(
        re.sub(
            r"[\d,]+ nodes and [\d,]+ links",
            f"{len(graph['nodes']):,} nodes and {len(graph['links']):,} links",
            text,
        )
    )
    subprocess.run(
        [str(ROOT / "scripts/graph-scrub.sh")],
        cwd=root,
        check=True,
        capture_output=True,
        timeout=60,
    )
    return pins
