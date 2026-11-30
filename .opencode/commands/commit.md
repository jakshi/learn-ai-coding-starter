---
description: Review and commit project changes, then pull and rebase from origin/main
---

Run these steps from the project root:

1. Review the staged and unstaged changes with `git status --short`, `git diff --cached`, and `git diff`. Inspect any untracked files that would be staged.
2. If the commit message below is blank, ask for one before staging. Otherwise, run `git add -A`. After staging succeeds, use `git commit -m` with the supplied message as one shell-quoted argument. Preserve the message as entered.
3. After the commit succeeds, run `git pull --rebase origin main`. Report the commit and the pull result. If the rebase stops on conflicts, report them and leave the rebase in progress.

Commit message:
$ARGUMENTS
