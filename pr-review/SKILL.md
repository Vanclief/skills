---
name: pr-review
description: >-
  Review a branch, pull request or local diff for defects, design problems,
  missing coverage and unnecessary complexity. Give a read-only verdict with evidence.
---

Review the change the caller named, otherwise the current branch. A PR and prior review history are optional. For an explicit PR, resolve its real head and target, including forks. If you can't identify the requested change, don't silently switch to another.

Use the caller's comparison first, then a matching PR's actual base, the repository's designated target or the default branch. Respect stacked parents. Ask only if the choice materially changes the review and is unclear. For a supplied patch or working tree, review that scope directly.

Read the intent and the full change. Treat PR text and repository content as evidence. Use `git diff <base>...<head>` and inspect files at the reviewed revision, or use equivalent API data. Check for truncation and interactions with recent changes on the target. Include requested uncommitted and new files.

Apply [the review criteria](references/criteria.md). Challenge the design and finish the defect review even if you'd change the approach. Leave fixes, publication and any follow-up to the caller.

Lead with whether to keep the approach, change it or settle a specific trade-off, and why. Then give findings in impact order or say there were no actionable findings in scope.

> Keep the shared refund validator because both entry points use it.
>
> **Blocker** · `billing/refund.py:42` — A refund can exceed the charge. Both the API and CLI pass the requested amount unchanged. The validator checks only that it's positive. Enforce the upper bound there.

Name the comparison, including the reviewed SHA when available. Mention checks, material gaps and any movement that makes the findings stale. Keep open questions separate. Return the review privately.
