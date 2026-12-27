#!/bin/bash
# Keeps the published graph free of paths from the machine that built it.
# Usage: scripts/graph-scrub.sh [file or folder ...]      (default: graph docs/graph.html)
# Rewrites every path under the repository to a path relative to its root, then fails if a path into a
# home folder, or the name of the user who ran it, is still left. Run it after graph/build.py and before a commit.
set -euo pipefail
root=$(git rev-parse --show-toplevel)
cd "$root"
[ $# -gt 0 ] || set -- graph docs/graph.html
home_dir="${HOME%/}"
user="${USER:-$(id -un)}"

# graphify's own machine-local files are never published
skip() { case "$1" in */cache/*|*/memory/*|*/.graphify_root|*/.graphify_python|*.sig) return 0 ;; esac; return 1; }

changed=0; left=0
while IFS= read -r -d '' f; do
  skip "$f" && continue
  grep -Iq . "$f" 2>/dev/null || continue          # text files only
  if grep -qF -e "$root" -e "$home_dir" "$f"; then
    ROOT="$root" HOME_DIR="$home_dir" perl -i -pe '
      s{\Q$ENV{ROOT}\E/}{}g;        # /abs/repo/x  -> x
      s{\Q$ENV{ROOT}\E}{.}g;        # /abs/repo    -> .
      s{\Q$ENV{HOME_DIR}\E/}{~/}g;  # anything else under the home folder
      s{\Q$ENV{HOME_DIR}\E}{~}g;
    ' "$f"
    changed=$((changed + 1))
  fi
  n=$(grep -IcE -e '/(Users|home|root|mnt|tmp|var/folders)/[A-Za-z0-9._-]+' -e '(^|[" (=])~/' -e "(^|[^A-Za-z0-9])$user([^A-Za-z0-9]|\$)" "$f" || true)
  if [ "${n:-0}" -gt 0 ]; then echo "graph-scrub: $f still has $n line(s) with a local path or user name" >&2; left=1; fi
done < <(find "$@" -type f -print0)

echo "graph-scrub: rewrote $changed file(s)"
[ "$left" -eq 0 ] || { echo "graph-scrub: not safe to publish yet" >&2; exit 1; }
echo "graph-scrub: no local paths left"
