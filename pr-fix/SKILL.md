---
name: pr-fix
description: >-
  Fix review findings on a branch or pull request. When no findings are
  available, inspect the diff and repair confirmed problems.
disable-model-invocation: true
---

Work on the named branch or PR, otherwise the current branch. No PR, prior skill run or review file is required. For an explicit PR, verify its open head and repository before writing. Follow the caller's scope, including local-only work. Never open or merge a PR, post comments or resolve threads.

## Find the work

Start with the findings the caller gave you, including earlier messages. If none were supplied, look for relevant review comments on the associated PR when available. Treat comments as leads. Check each against the current code, respect settled decisions and skip anything already fixed. For concrete findings, go straight to repair without requiring a base or another review.

If there are no findings to work from, inspect the change yourself. Use the caller's base, the matching PR's actual base, the repository's designated target or the default branch, in that order. State the comparison. If the branch is stacked, use its actual parent. Ask only if the choice matters and is unclear. Review the merge-base diff, trace affected callers and failure paths, and look for missing coverage. Honor a narrower request such as fixing only a particular CI failure.

## Repair and verify

Fix confirmed problems in scope. Reproduce defects where practical and add regression tests for behavior the suite missed. If a fix needs a product or contract decision, explain the trade-off and your recommendation. Finish independent repairs while it is open.

Inspect your diff. Run focused tests and the repository's required checks. Investigate new failures and report anything you couldn't verify. Follow [gitgud](../gitgud/SKILL.md) for commits and ordinary pushes to the verified head. Preserve unrelated work. Never rebase, rewrite history or include unrelated local commits.

Report what changed, what you skipped and why, checks, and where the fixes landed. Stop there unless the caller requested another pass.
