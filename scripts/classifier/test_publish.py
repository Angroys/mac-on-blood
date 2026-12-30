"""Offline publication tests. Only local temporary repositories receive fixture pushes."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import classify
import progress
import publish as p


class PublicationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(
            dir=p.ROOT / "target" if (p.ROOT / "target").exists() else p.ROOT
        )
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.db = classify.connect(self.root)
        self.addCleanup(self.db.close)
        self.sample = (
            "fixture/parser",
            0,
            {
                "repo": "fixture/parser",
                "blood_files": "3+",
                "description": "A parser",
                "kind": "lib",
            },
            "Libraries",
            "",
        )
        classify.enqueue(self.db, [self.sample])

    def accept(self):
        classify.drain(
            self.db,
            1,
            lambda: True,
            lambda _: {"topic": "Libraries", "type": "project", "probability": 0.85},
        )

    def test_only_accepted_and_current(self):
        self.assertFalse(p.eligible(self.root))
        self.accept()
        self.assertEqual(list(p.eligible(self.root)), ["fixture/parser"])
        for field, value in [
            ("probability", 0.50),
            ("flag", "small"),
            ("bucket", "review"),
            ("status", "failed"),
            ("decision", "not-blood"),
        ]:
            self.db.execute(f"update queue set {field}=?", (value,))
            self.db.commit()
            self.assertFalse(p.eligible(self.root))
            classify.enqueue(self.db, [self.sample])
            self.db.execute(
                "update queue set probability=0.85,flag='',bucket='accepted',status='done',decision='blood'"
            )
            self.db.commit()
        with patch.object(p, "resolve") as resolve:
            self.assertFalse(
                p.candidates(
                    p.eligible(self.root),
                    set(),
                    {"fixture/parser": {"description": "stale"}},
                )
            )
            resolve.assert_not_called()

    def test_resume_and_refuse_unexpected_head(self):
        state = {"sending": "b" * 40, "tip": "a" * 40}
        self.assertEqual(p.active_branch(state, p.BASE, "b" * 40)[1], "b" * 40)
        self.assertEqual(state["tip"], "b" * 40)
        with self.assertRaises(p.Hold):
            p.active_branch(state, p.BASE, "c" * 40)
        with self.assertRaises(p.Hold):
            p.remote("main")

    def test_topic_layout_and_repeated_batches(self):
        root = self.root / "catalogue"
        root.mkdir()
        p.git(root, "init", "--quiet")
        files = p.files_for(True) + ["libraries/README.md"]
        files.extend(
            str(path.relative_to(p.ROOT))
            for path in (p.ROOT / "libraries/topics").glob("*.md")
        )
        for name in files:
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p.ROOT / name, root / name)
        old = p.records((root / "graph/catalogue.tsv").read_text())
        projects = [row for row in old.values() if row["area"] == "projects"]
        new = sum(row["group"] == "New projects" for row in projects)
        entry = {
            "topic": "Apps",
            "kind": "app",
            "stars": 2,
            "license": "MIT",
            "description": "Example",
            "sha": "1" * 40,
        }
        batch = {
            "fixture/example": entry,
            "second/example": entry,
            "third/example": dict(entry, topic="Libraries"),
        }
        pins = p.render(root, batch)
        self.assertEqual(
            set(pins),
            {
                "projects/apps/example",
                "projects/apps/second-example",
                "projects/libraries/example",
            },
        )
        self.assertFalse(p.render(root, {"fourth/link": dict(entry, sha="a" * 64)}))
        listing = (root / "projects/README.md").read_text()
        self.assertIn(f"| Total | {len(projects) + 4:,} | {new + 4} |", listing)
        self.assertIn(f"to the {new + 4} additions", listing)
        self.assertIn(f"includes {new + 4} projects", (root / "README.md").read_text())
        self.assertIn(f"{new + 4} new projects", (root / "docs/index.html").read_text())
        self.assertFalse((root / "ecosystem").exists())
        self.assertFalse((root / "apps").exists())

    def test_publication_and_progress(self):
        self.accept()
        dest = self.root / "remote.git"
        dest.mkdir()
        p.git(dest, "init", "--bare", "--quiet")
        p.git(
            dest,
            "fetch",
            "--no-tags",
            "--no-recurse-submodules",
            str(p.ROOT),
            p.SEED + ":refs/heads/main",
        )
        state = {"tip": None, "base": p.SEED, "name": "blood-filtered-" + p.SEED[:16]}
        meta = {
            "repo": "fixture/parser",
            "description": "A parser",
            "kind": "lib",
            "license": "MIT",
            "stars": "2",
        }
        with (
            patch.object(p, "DEST", str(dest)),
            patch.object(p, "DATA", self.root),
            patch.object(p.classify, "rows", return_value=[meta]),
            patch.object(p, "resolve", return_value="1" * 40),
        ):
            p.run(state, True, False)
            p.save(self.root, state)
            self.assertEqual(state["branch"], ["fixture/parser"])
            self.assertIn("Pushed, awaiting merge   1", progress.report(self.root))
            first = state["tip"]
            self.assertEqual(p.remote(state["name"]), (p.SEED, first))
            # Resume as if the previous push completed but its response was lost.
            state.update(tip=None, sending=first)
            p.run(state, True, False)
            self.assertEqual(first, state["tip"])
            self.assertIn(
                "fixture/parser",
                p.read_git(dest, first, "ecosystem/topics/libraries/README.md"),
            )
            self.assertIn("1,142", p.read_git(dest, first, "docs/index.html"))
            self.assertIn("1,142", p.read_git(dest, first, "README.md"))
            self.assertEqual(len(p.git_catalogue(first)), 1489)
            hook = dest / "hooks/update"
            hook.write_text(
                '#!/bin/sh\necho "GH013: pull request required" >&2\nexit 1\n'
            )
            hook.chmod(0o700)
            self.assertEqual(p.remote(state["name"]), (p.SEED, first))
            merged = []

            def fake_merge(state, branch, base, tip, request=None):
                merged.append((branch, base, tip))
                state.update(
                    main=sorted(set(state["main"]) | set(state["branch"])),
                    branch=[],
                    status="Verified PR #1 on main",
                )
                state.pop("protectedTip", None)

            with patch.object(p, "merge_protected", side_effect=fake_merge):
                p.run(state, True, True)
            self.assertEqual(merged, [(state["name"], p.SEED, first)])
            self.assertEqual(state["branch"], [])
            self.assertIn("Verified PR", state["status"])
            # Independent local server state for the permitted fast-forward case.
            hook.rename(dest / "test-policy")
            state.update(tip=first, branch=["fixture/parser"], base=p.SEED)
            p.run(state, True, True)
            self.assertEqual(p.remote(state["name"]), (first, first))
            p.run(state, True, True)
            self.assertEqual(state["main"], ["fixture/parser"])
            self.assertEqual(state["branch"], [])
            self.assertIsNone(state["tip"])
            p.save(self.root, state)
            self.assertIn("On main              1", progress.report(self.root))
            self.assertEqual(
                json.loads((self.root / "publication.json").read_text())["status"],
                "No new accepted projects",
            )

    def test_pull_request_checks(self):
        branch = "blood-filtered-" + "a" * 16
        pr = dict(
            state="open",
            draft=False,
            number=7,
            body=p.MARKER,
            head=dict(ref=branch, sha="b" * 40, repo=dict(full_name=p.REPO)),
            base=dict(ref="main", sha="a" * 40, repo=dict(full_name=p.REPO)),
            mergeable=True,
            mergeable_state="clean",
        )
        p.check_pr(pr, branch, "a" * 40, "b" * 40)
        with self.assertRaises(p.Hold):
            p.check_pr(dict(pr, draft=True), branch, "a" * 40, "b" * 40)

        state = dict(base="a" * 40, tip="b" * 40, name=branch, branch=["test/one"], main=[])
        calls = []

        def request(method, path, query="", **fields):
            calls.append((method, path, query, fields))
            if method == "GET" and path == "pulls":
                return []
            if method == "GET" and path == "pulls/7":
                return dict(pr, mergeable=None, mergeable_state="unknown")
            return pr

        with (
            patch.object(p, "remote", return_value=("a" * 40, "b" * 40)),
            patch.object(p, "DATA", self.root),
        ):
            p.merge_protected(state, branch, "a" * 40, "b" * 40, request)
        self.assertEqual([c[0] for c in calls], ["GET", "POST", "GET"])
        self.assertEqual(state["branch"], ["test/one"])
        self.assertIn("waiting", state["status"])


if __name__ == "__main__":
    unittest.main()
