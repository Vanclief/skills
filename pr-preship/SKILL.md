---
name: pr-preship
description: >-
  Prepare a branch or pull request for merge by cleaning up commits,
  rebasing where needed and checking readiness. A status request is read-only.
disable-model-invocation: true
---

Use the named branch or PR, otherwise the current branch. Work from live Git state. No PR, prior skill run, saved review or handoff is required. Follow [gitgud](../gitgud/SKILL.md). Never open, merge, enqueue, approve or deploy. For a status question, identify the comparison and check readiness read-only.

## Prepare history

Use the caller's target, then the matching PR's actual base, the repository's designated target or the default branch. Respect stacked parents. Verify the range before rewriting. If it's ambiguous, check what you can and ask about the specific choice.

Fetch relevant refs when available. Identify the source tip, target and exact push destination, including forks. Save the original remote head SHA before rewriting. Preserve the user's checkout and unrelated work. Don't rewrite shared or protected branches, branches others have stacked work on, or history with unexplained divergence. You can still report readiness.

- Inspect the commits and net diff. Leave good history alone. Fold WIP and fixups into the changes they complete, keeping tests, docs, attribution and required trailers with them. Use a clean worktree and keep the original tip recoverable. Verify folding alone preserves the exact tree.
- Rebase onto the target if needed. Resolve conflicts only where both intents are clear. Inspect `git range-diff` and the resulting diff for lost work, migration collisions and changes in behavior. If a previous review is available, focus on what changed since then and the integration itself.
- Run the applicable checks on the result. Withhold publication on unexplained changes, lost work or failing required checks. Don't start a separate review or repair workflow.

## Publish

An explicit preship request covers preparing and publishing this task branch unless the caller limits it. Honor local-only requests. Recheck the destination, head and target before pushing. A changed head or destination stops publication. If the target advances, recheck the integration and tests. Skip unchanged history. Use a normal push for new branches and fast-forwards. For a permitted rewrite, use only the original full SHA and full branch ref.

```sh
git push --force-with-lease="$REF:$OLD_SHA" "$REMOTE" "$CANDIDATE:$REF"
```

Verify the remote tip, even after a timeout. Never retry a rejected lease or change destinations. Keep unpublished work recoverable.

## Check readiness

Report the branch, target, what changed, checks and what was pushed. Without a PR, report branch readiness and any remaining issues. GitHub approvals and merge status don't apply.

For a PR, verify the current head and target, open and draft state, mergeability, required checks, approvals and unresolved blocking threads. Flag pending or unknown results. Only call it ready to merge when the current comparison satisfies the repository's requirements. Stop before merge.
