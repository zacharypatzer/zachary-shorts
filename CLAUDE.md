# Rules for any Claude session working in this repo

This repo is Zachary Patzer's backup AND the live website (docs/ = ZacharyPatzer.com via GitHub Pages).

## Never delete files by accident (added Dec 15, 2026)
On Dec 15, 2026 a commit that only meant to add one cover image deleted 3,604 files,
including docs/ (the website went unbuildable). It was restored the same day.

1. Clone the whole repo normally. Never commit from a sparse, partial or hand-built checkout,
   and never build a commit from a fresh `git init` or a temporary index.
2. Stage only the files you changed: `git add path/to/file`. Never `git add -A`, `git add .`,
   or `git commit -a` unless every file in the repo is checked out.
3. Before every push, run `bash pipeline/scripts/safe_push.sh` instead of `git push`.
   It stops the push if any file would be deleted or the website/workflow files would go missing.
   Only use `ALLOW_DELETE=1` when Zachary asked for those exact files to be removed.
4. After pushing, show proof: the commit id and `git diff --stat` of what changed.

Start with pipeline/START_HERE.md.
