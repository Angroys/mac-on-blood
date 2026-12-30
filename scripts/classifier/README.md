# Classifying watcher discoveries

The user service `blood-classify.service` runs after `blood-discover-telegram.service`.
The independent `blood-classify.timer` also wakes it one minute after a batch finishes.
Both units link to this directory. Keep this worktree available while the units are enabled.
The Telegram watcher itself is unchanged.

## Reading the results

All output stays under `target/classifier/` and is ignored by Git.

- `results.tsv` lists every queued, completed, held or failed repository. Filter `telegram` to 1 for Telegram links.
- `accepted.tsv` lists likely Blood projects that passed the additional filters.
- `topics/` contains one file per topic with the same accepted rows, grouped by topic.
- `queue.sqlite` stores evidence, retry times and completed decisions. Reports are replaced atomically.

The `probability` column holds Dory's estimate from 0 to 1. It is uncalibrated and uses saved watcher metadata,
without checking out or executing any project. For repositories the watcher marked as sorted, Dory also
receives the earlier model's positive README assessment as fallible evidence. Pending and unsorted
entries have no such assessment. Only a score strictly above 0.50 gives a `blood` decision.
Exactly 0.50 gives `not-blood`. Empty scores mean no decision yet.

The `bucket` column controls filtering independently of the language decision.

- `accepted` means Dory identified a Blood project, a description was available and no review flag was raised.
- `review` holds likely Blood matches with limited evidence, an earlier classifier rejection, no detected licence,
  fewer than three Blood files, incidental use, uncertain purpose, or learning, reference, starter or benchmark material.
- `excluded` holds scores of 0.50 or below.

The `hint` comes from the first matching rule in `TOPICS` in `classify.py`. For Telegram links
without a discovery record, the catalogue supplies a fallback description and topic. Publishing
a new topic for a watcher discovery therefore leaves its original evidence and score intact.
Dory selects a `topic` from those same fixed labels. If it returns Other, the hint breaks the tie.
The labels are AI and agents, Graphics, audio and games, Language tools and compilers, Databases and servers,
Systems and hardware, Web and network, Command line, Libraries, Apps and Other.
The `category` column records the type of project and `flag` records the local review rule.

## How the queue works

The input directory defaults to the primary checkout's `community/` beside the shared Git directory.
The classifier only reads watcher outputs there. It reads repository names from `telegram-log.tsv`,
both kept and rejected results from `discover-seen.tsv`, descriptions from `discovered.tsv` and
pending names from `discover-state.json`. The local catalogue and earlier discovery descriptions help
with Telegram links already known to the watcher. Message text, message identifiers and chat links
are left out of the queue and model requests.

Each repository is keyed by lower-case GitHub owner and project name. Telegram entries go first.
A changed evidence record, topic hint, filter flag, model, prompt, schema or threshold triggers rescoring.
Private, missing, archived, empty and forked projects and links without usable evidence wait for a change.
The classifier skips identified poker bots, sports betting and online casino projects.

At most 12 requests run per batch, one at a time. The classifier checks local vLLM running and waiting
counts before each request. If Dory is busy or unavailable, the next timer run retries without spending
an attempt. Invalid answers, including duplicate fields and incomplete responses, are retried after
1, 2, 4 and 8 minutes. Within each priority level, due retries run before new work. Five invalid answers mark a row
`failed`. A changed input or the `--retry-failed` option requeues it. A file lock prevents parallel batches.

Classification calls local Dory only. It does not send Telegram messages or change the upstream
watcher's discovery and model settings.

## Live progress and publication

`progress.py` reads the queue and the last verified publication snapshot in
`target/classifier/publication.json`. Cleared counts only accepted projects. Processed includes
accepted, excluded and review decisions. The denominator excludes entries awaiting evidence.
The main and branch counts are intersections with the accepted queue.

The user service `blood-publish.service` runs after `blood-classify.service` exits. It verifies
the destination, compares accepted entries with the GitHub catalogue and groups up to 12 additions
per push. A public repository must have a resolvable commit and matching watcher metadata.
The publisher builds in an isolated temporary Git directory, pins SHA-1 commits and links SHA-256
repositories. It refreshes the affected topic pages, totals, landing page, catalogue and graph.
Local classifier files, queue contents and unrelated edits stay outside the release.

Each batch passes the repository guard before commit. A lock prevents overlapping runs.
Before pushing, the publisher checks both remote heads and rechecks approvals. It records the
intended commit before sending it so the next run can reconcile a lost response. An unexpected
release branch change stops publication. If the branch is already merged, the next additions
start from the new main.

The service first tries a normal fast-forward. When GitHub requires a pull request (GH013),
the publisher opens or reuses a pull request for the checked branch and merges it when the
guard check is clean. It does not force push or change branch rules. A pull request that is
still waiting for checks stays open, and the next run tries the same branch again.

## Service registration

Register the three unit files by absolute path with the user service manager, enable them and start the timer.
The service's installation target pulls it in on each Telegram watcher run. Its ordering dependency lets
the watcher finish first. The timer also runs when no new Telegram links arrive.
Both services locate their scripts using the unit directory. Disable the timer and both services
before removing this worktree.

Classification needs only the Python standard library. Publication also needs Git and the graphify
package used by the catalogue builder. The offline tests exercise the classifier with fixtures and
test release recovery, branch protection and publication against a temporary local Git remote.
