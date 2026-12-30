import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import classify as c


def answer(p=0.9, topic="Other", kind="project"):
    return {"probability": p, "topic": topic, "type": kind}


class PipelineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(
            dir=c.ROOT / "target" if (c.ROOT / "target").exists() else c.ROOT
        )
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        self.db = c.connect(self.d)
        self.addCleanup(self.db.close)
        self.write(
            "telegram-log.tsv",
            "message\tchecked\tlink\trepos\n1\ttoday\tignored\tExample/Zip.git example/zip Example/Missing bad://name\n",
        )
        self.write(
            "discover-seen.tsv",
            "repo\tsource\treason\nexample/zip\tgithub\tsorted\nexample/templates\tgithub\t2 .blood files\nexample/secret\ttelegram\tprivate\nexample/none\tgithub\t0 .blood files\n",
        )
        self.write(
            "discovered.tsv",
            "repo\tsource\tkind\tdescription\nEXAMPLE/zip\tgithub\tcli\tCommand line compression\n",
        )
        self.write(
            "discover-state.json",
            json.dumps({"pending": ["Example/ZIP", "Example/Database"]}),
        )
        self.load()

    def load(self):
        c.enqueue(self.db, c.snapshot(self.d, self.d / "catalogue.tsv"))

    def write(self, file, contents):
        (self.d / file).write_text(contents)

    def row(self, name="zip"):
        return self.db.execute(
            "select * from queue where repo=?", ("example/" + name,)
        ).fetchone()

    def test_telegram_priority_and_dedup(self):
        self.assertEqual(self.db.execute("select count(*) from queue").fetchone()[0], 6)
        self.assertEqual(self.row("secret")["status"], "waiting")
        self.assertEqual(self.row("missing")["flag"], "missing-evidence")
        self.assertEqual(self.row()["hint"], "Command line")
        self.assertEqual(self.row("database")["hint"], "Databases and servers")
        self.assertEqual(self.row("templates")["flag"], "starter")
        self.assertNotIn("ignored", self.row()["evidence"])
        predict = Mock(return_value=answer())
        c.drain(self.db, 1, lambda: True, predict)
        self.assertEqual(self.row()["bucket"], "accepted")
        self.assertEqual(self.row()["topic"], "Command line")
        self.load()
        self.assertEqual(self.row()["status"], "done")
        self.write(
            "discovered.tsv",
            "repo\tsource\tkind\tdescription\nexample/zip\tgithub\tcli\tA new compiler\n",
        )
        self.load()
        self.assertEqual(self.row()["status"], "queued")
        self.assertIsNone(self.row()["probability"])

    def test_threshold_and_filters(self):
        for p, result in [
            (0, "not-blood"),
            (0.499, "not-blood"),
            (0.50, "not-blood"),
            (0.501, "blood"),
            (1, "blood"),
        ]:
            self.assertEqual(c.verdict(self.row(), answer(p))[3], result)
        for kind in (
            "learning",
            "benchmark",
            "starter",
            "reference",
            "minor-use",
            "uncertain",
            "unrelated",
        ):
            self.assertEqual(c.verdict(self.row(), answer(kind=kind))[-1], "review")
        self.assertEqual(c.verdict(self.row("templates"), answer())[-1], "review")
        self.assertEqual(c.verdict(self.row("database"), answer())[-1], "review")
        self.assertEqual(c.verdict(self.row("none"), answer(0))[-1], "excluded")
        with self.assertRaises(ValueError):
            c.verdict(self.row("none"), answer(0.8))

    def test_busy_offline_and_resume(self):
        predict = Mock(return_value=answer())
        c.drain(self.db, 1, lambda: False, predict)
        predict.assert_not_called()
        for exc in (c.Busy(), OSError()):
            c.drain(self.db, 1, lambda: True, Mock(side_effect=exc))
        self.assertEqual(self.row()["attempts"], 0)
        reopened = c.connect(self.d)
        self.addCleanup(reopened.close)
        c.drain(reopened, 2, Mock(side_effect=[True, False]), predict)
        self.assertEqual(self.row()["status"], "done")
        predict.assert_called_once()

    def test_invalid_output_backoff(self):
        for invalid in (
            None,
            {},
            answer(True),
            answer(1.1),
            answer(-0.1),
            answer("0.8"),
            answer(None),
            answer(float("nan")),
            answer(topic="custom"),
            answer(kind="unknown"),
        ):
            with self.assertRaises(ValueError):
                c.verdict(self.row(), invalid)
        with patch.object(c.time, "time", return_value=10):
            c.drain(self.db, 1, lambda: True, lambda _: answer(-1))
            self.assertEqual(self.row()["due"], 70)
            c.drain(self.db, 1, lambda: True, lambda _: answer())
            self.assertEqual(self.row()["attempts"], 1)
            for n in range(1, c.MAX_TRIES):
                self.db.execute("update queue set due=0 where repo='example/zip'")
                c.drain(self.db, 1, lambda: True, lambda _: None)
        self.assertEqual(self.row()["status"], "failed")
        self.assertIsNone(self.row()["decision"])
        self.load()
        self.assertEqual(self.row()["status"], "failed")

    def test_queue_drains_once(self):
        pending = ["unit/repo-" + str(i) for i in range(90)]
        self.write("discover-state.json", json.dumps({"pending": pending * 2}))
        self.load()
        predict = Mock(
            side_effect=lambda row: answer(0 if row["repo"] == "example/none" else 0.91)
        )
        c.drain(self.db, 100, lambda: False, predict)
        c.drain(self.db, 12, lambda: True, predict)
        self.assertEqual(predict.call_count, 12)
        self.load()
        c.drain(self.db, 150, lambda: True, predict)
        self.assertEqual(predict.call_count, 94)
        c.export(self.db, self.d)
        self.assertEqual(
            [r["repo"] for r in c.rows(self.d / "accepted.tsv")], ["example/zip"]
        )
        self.assertEqual(len(list(c.rows(self.d / "results.tsv"))), 96)
        topic_files = list((self.d / "topics").glob("*.tsv"))
        self.assertEqual(len(topic_files), len(c.TOPICS))
        self.assertEqual(
            [r["repo"] for f in topic_files for r in c.rows(f)], ["example/zip"]
        )

    def test_due_retries_do_not_starve_behind_fresh_jobs(self):
        pending = ["unit/repo-" + str(i) for i in range(100)]
        self.write("discover-state.json", json.dumps({"pending": pending}))
        self.load()
        with patch.object(c.time, "time", return_value=10):
            c.drain(self.db, 1, lambda: True, lambda _: None)
        # New Telegram jobs take precedence over an ordinary backlog, as do
        # eligible retries within their own priority level.
        self.write(
            "telegram-log.tsv",
            "message\tchecked\tlink\trepos\n2\ttoday\tignored\tunit/repo-3 unit/repo-4\n",
        )
        self.load()
        processed = []

        def predict(row):
            processed.append(row["repo"])
            return answer()

        with patch.object(c.time, "time", return_value=69):
            c.drain(self.db, 1, lambda: True, predict)
        with patch.object(c.time, "time", return_value=70):
            c.drain(self.db, 2, lambda: True, predict)
        self.assertEqual(processed, ["unit/repo-3", "example/zip", "unit/repo-4"])
        self.assertEqual(self.row()["status"], "done")
        self.assertEqual(self.row()["error"], "")

    def test_incomplete_and_ambiguous_responses_retried(self):
        valid = {"message": {"content": json.dumps(answer())}}
        duplicate = (
            '{"probability":0.1,"topic":"Apps","type":"project","probability":0.9}'
        )
        for choices in [
            [{"message": {"content": duplicate}}],
            [dict(valid, finish_reason="length")],
            [valid, valid],
            [None],
            [{"message": {"content": "not json"}}],
        ]:
            with (
                self.subTest(choices=choices),
                patch.object(
                    c, "request", return_value=json.dumps({"choices": choices})
                ),
                self.assertRaises(ValueError),
            ):
                c.ask(self.row())
        with patch.object(
            c,
            "request",
            return_value=json.dumps({"choices": [{"message": {"content": duplicate}}]}),
        ):
            c.drain(self.db, 1, lambda: True, c.ask)
        self.assertEqual(self.row()["status"], "queued")
        self.assertEqual(self.row()["attempts"], 1)
        self.assertIsNone(self.row()["decision"])

    def test_sorted_evidence_is_distinct_from_pending(self):
        self.assertIn("prior_assessment", json.loads(self.row()["evidence"]))
        self.assertNotIn(
            "prior_assessment", json.loads(self.row("database")["evidence"])
        )
        self.assertEqual(c.verdict(self.row(), answer(0.5))[3], "not-blood")
        with (self.d / "discover-seen.tsv").open("a") as f:
            f.write("example/zip\ttelegram\tunsorted\n")
        self.load()
        self.assertNotIn("prior_assessment", json.loads(self.row()["evidence"]))

    def test_saved_evidence_and_licence_filter(self):
        self.write(
            "found-by-openrouter.tsv",
            "repo\tdescription\nexample/missing\tSmall CLI\nexample/unrelated\tApp\n",
        )
        self.load()
        self.assertIsNone(self.row("unrelated"))
        self.assertEqual(self.row("missing")["flag"], "unverified-source")
        with (self.d / "discover-seen.tsv").open("a") as out:
            out.write("example/missing\ttelegram\tno licence\n")
        self.load()
        row = self.row("missing")
        self.assertEqual(row["flag"], "no-licence")
        self.assertEqual(c.verdict(row, answer())[-1], "review")

    def test_changed_source_and_telegram_priority(self):
        self.write(
            "telegram-log.tsv",
            "message\tchecked\tlink\trepos\n2\ttoday\tignored\texample/database\n",
        )
        self.load()
        self.assertEqual(self.row("database")["telegram"], 1)
        self.write("discover-state.json", "{")
        with self.assertRaises(json.JSONDecodeError):
            self.load()
        self.assertEqual(self.row("database")["status"], "queued")

    def test_model_format_and_busy_metrics(self):
        with patch.object(c, "request") as req:
            for metrics, expected in [
                ("", False),
                ("vllm:num_requests_running 0", False),
                (
                    "vllm:num_requests_running invalid\nvllm:num_requests_waiting 0",
                    False,
                ),
                (
                    'vllm:num_requests_running{a="b"} 0.0\nvllm:num_requests_waiting 1',
                    False,
                ),
                ("vllm:num_requests_running 0\nvllm:num_requests_waiting 0.0", True),
            ]:
                req.return_value = metrics
                self.assertEqual(c.idle(), expected)
            req.return_value = json.dumps(
                {"choices": [{"message": {"content": json.dumps(answer())}}]}
            )
            self.assertEqual(c.ask(self.row()), answer())
            body = req.call_args.args[1]
            self.assertEqual(body["model"], c.MODEL)
            self.assertNotIn("ignored", str(body))

    def test_telegram_known_project(self):
        self.write(
            "catalogue.tsv",
            "url\twhat\ttopic\nhttps://github.com/example/missing\tBuild games\tGraphics, audio and games\n",
        )
        self.load()
        self.assertEqual(self.row("missing")["hint"], "Graphics, audio and games")
        self.assertEqual(self.row("missing")["status"], "queued")

    def test_topic_publication_does_not_requeue_watcher_results(self):
        c.drain(self.db, 1, lambda: True, lambda _: answer(topic="Libraries"))
        before = dict(self.row())
        self.write(
            "catalogue.tsv",
            "url\twhat\ttopic\nhttps://github.com/example/zip\tCompression toolkit\tLibraries\n",
        )
        self.load()
        self.assertEqual(dict(self.row()), before)
        self.assertEqual(self.row()["status"], "done")
        self.assertEqual(self.row()["topic"], "Libraries")
        self.assertEqual(self.row()["hint"], "Command line")


if __name__ == "__main__":
    unittest.main()
