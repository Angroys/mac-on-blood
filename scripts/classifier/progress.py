#!/usr/bin/env python3
"""Read the current classifier and publisher state without modifying it."""

import json
import sqlite3
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "target/classifier"


def report(folder=DATA):
    path = folder / "queue.sqlite"
    if not path.is_file():
        return "Waiting for the first classifier batch."
    db = sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)
    try:
        with db:
            db.execute("BEGIN")
            counts = dict(
                db.execute("select status,count(*) from queue group by status")
            )
            buckets = dict(
                db.execute(
                    "select bucket,count(*) from queue where status='done' group by bucket"
                )
            )
            accepted = {
                r[0]
                for r in db.execute(
                    "select repo from queue where status='done' and bucket='accepted'"
                )
            }
            topics = list(
                db.execute(
                    "select topic,count(*) from queue where status='done' and bucket='accepted' group by topic order by 2 desc,1"
                )
            )
    finally:
        db.close()
    state = folder / "publication.json"
    info = json.loads(state.read_text()) if state.exists() else {}
    total = sum(counts.values())
    done = counts.get("done", 0)
    waiting = counts.get("waiting", 0)
    ready = total - waiting
    progress = 100 * done / max(ready, 1)
    lines = [
        "Blood watcher  •  "
        + datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z"),
        "",
        f"Cleared for GitHub   {len(accepted):,}",
        f"Processed            {done:,} / {ready:,} scorable ({progress:.1f}%)",
        f"Excluded             {buckets.get('excluded', 0):,}",
        f"Review               {buckets.get('review', 0):,}",
        f"Queued               {counts.get('queued', 0):,}",
        f"Failed               {counts.get('failed', 0):,}",
        f"Awaiting evidence    {waiting:,}",
        f"Total tracked        {total:,}",
        "",
    ]
    if "main" in info:
        merged = set(info["main"]) & accepted
        pushed = (set(info.get("branch", [])) & accepted) - merged
        lines.extend(
            [
                f"On main              {len(merged):,}",
                f"Pushed, awaiting merge   {len(pushed):,}",
                f"Awaiting push        {len(accepted - merged - pushed):,}",
            ]
        )
    lines.append(
        "Publisher   " + info.get("status", "No verified publication snapshot yet")
    )
    if info.get("checked"):
        lines.append("Last check  " + info["checked"])
    if topics:
        lines.extend(["", "Cleared by topic"])
        for i in range(0, len(topics), 2):
            lines.append(
                "   ".join(
                    f"{topic:<30} {count:>4,}" for topic, count in topics[i : i + 2]
                )
            )
    return "\n".join(lines)


if __name__ == "__main__":
    print(report())
