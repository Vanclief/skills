---
name: pr-fix
description: >-
  Fix supplied findings on a branch or pull request. When the caller gives no
  findings or narrower task, review the change with pr-review first.
disable-model-invocation: true
---

Work on the named branch or PR, otherwise the current branch. No PR, prior skill run or review file is required. For an explicit PR, verify its open head and repository before writing. Follow the caller's scope, including local-only work. Never open or merge a PR, post comments or resolve threads.

## Find the work

If the caller supplied findings for this run, including in earlier messages, or named a specific task such as fixing a CI failure or addressing PR comments, work directly on that scope. Skip the full review unless requested. If the specified issues are already fixed, say so and stop.

Otherwise get one private, read-only review of the full change. A repeated bare request gets a fresh review of the current change, even in the same conversation. Use [pr-review](../pr-review/SKILL.md) to identify the comparison. Treat relevant comments on a matching PR as additional leads.

Start one fresh reviewer in a separate context without this conversation. Give it the absolute path of that skill to follow, the repository and exact comparison (including requested local changes), the intent and settled decisions. Withhold your assessment. Wait for the report before editing.

If a fresh reviewer is unavailable or fails, follow the same skill yourself through the verdict. Cover any missed or stale scope against the current change yourself. Report any self-review and remaining gaps. Never treat missing coverage as a clean result.

## Repair and verify

Check each lead against the current code. Respect settled decisions and skip anything already fixed. If a fix needs a product or contract decision, or the review recommends changing the approach, explain the trade-off and your recommendation. Leave that choice to the caller and defer repairs that depend on it.

Fix the remaining confirmed problems in scope. Reproduce defects where practical and add regression tests for behavior the suite missed.

Inspect your diff and verify each repair against the original finding. Run focused tests and the repository's required checks. Investigate new failures and report anything you couldn't verify. Follow [gitgud](../gitgud/SKILL.md) for commits and ordinary pushes to the verified head. Preserve unrelated work. Never rebase, rewrite history or include unrelated local commits.

Report what changed, what you skipped and why, checks, and where the fixes landed. If you ran a review, name the comparison and distinguish the reviewed revision from later repairs. Stop there unless the caller requested another pass.
