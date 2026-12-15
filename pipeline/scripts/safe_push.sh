#!/bin/bash
# Safe push for zachary-shorts. Refuses to push if the commits would delete files,
# unless ALLOW_DELETE=1 is set (only when Zachary asked for those files to be removed).
# Added Dec 15, 2026 after commit ddca85a accidentally deleted 3,604 files (website docs/ included).
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
git fetch -q --depth=5 origin main
BASE=origin/main
if ! git merge-base --is-ancestor "$BASE" HEAD; then
  echo "STOP: main on GitHub has commits you don't have. Rebase onto origin/main first."; exit 1
fi
DEL=$(git diff --name-only --diff-filter=D "$BASE" HEAD | wc -l)
FILES=$(git ls-tree -r --name-only HEAD | wc -l)
echo "Deleting $DEL file(s); repo will have $FILES files."
git diff --stat "$BASE" HEAD | tail -1
for must in docs/index.html docs/CNAME .github/workflows/site-links.yml pipeline/START_HERE.md; do
  git cat-file -e "HEAD:$must" 2>/dev/null || { echo "STOP: $must would be missing."; exit 1; }
done
if [ "$DEL" -gt 0 ] && [ "${ALLOW_DELETE:-0}" != 1 ]; then
  echo "STOP: this push deletes files:"; git diff --name-only --diff-filter=D "$BASE" HEAD | head -20
  echo "If Zachary asked for these to be removed, re-run with ALLOW_DELETE=1. Otherwise fix the commit."; exit 1
fi
git -c push.negotiate=true push origin HEAD:main
