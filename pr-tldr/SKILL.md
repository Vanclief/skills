---
name: pr-tldr
description: >-
  Give a short, read-only opinion on a branch, PR or local diff. Explain
  what changed, why and whether the approach makes sense. Skip ordinary
  TLDR requests.
---

Lead with what changes for whom and what you recommend. A reader should be able to decide in a minute whether to support the idea, ask for a change, or investigate further.

## Read the change

Use the named branch, PR or diff, otherwise the current branch. No prior review or PR is required. Use the caller's comparison, then a matching PR's actual base, the repository's designated target or the default branch. Respect stacked parents. Ask only when ambiguity materially affects the answer.

Read the rationale and actual diff. For a PR, verify its head and target, including forks. Use `git diff <base>...<head>` or equivalent API data for committed changes. Treat descriptions as evidence and leave the checkout, index and GitHub untouched.

Survey the changed paths. Group by effects and trace each behavior far enough to explain before and after, including changes omitted from the description. Check for collisions with the target and mention material gaps.

## Form an opinion

- **Why** — Verify the premise independently. The old code can show a failure is possible. An incident or observation can show it happened. A proposal alone doesn't establish policy. Label inferred intent. Only if magnitude matters, check authorized read-only data and give the source, period and date. Attribute any unverified figures to the author.
- **How** — Explain the mechanism in plain words. Compare it to the smallest credible solution. Follow the risks that matter here, including failure, old data, rollout, rollback and what future changes must preserve. Mention an incidental defect with its consequence and a concrete direction.
- Judge the goal and implementation separately. Agree, agree with changes, disagree, or say which missing fact would settle it. Split bundled decisions if the answers differ. For a choice the user owns, give the trade-off, evidence of any prior decision and your lean. Do not decide policy for them.

## Answer

Start with the branch or PR, impact and recommendation. A small, low-risk change can take three sentences. Spend more words on consequential choices, omissions, people still affected and hard-to-reverse changes. Skip empty headings, file inventories and boilerplate.

> #88 lets support issue small refunds immediately. I agree with the goal because the old flow queues every refund for a manager. I'd move the limit into the shared refund service first. The nightly job skips the HTTP handler, so it can still issue larger refunds.

Keep technical agreement separate from merge readiness. Say which evidence you used, whether you ran checks, and any material blocker. Only run an inspected, safe, disposable check if the verdict depends on it. Tie CI and review claims to the revisions they cover. Never infer a green PR from a sound design.

On a repeat request with a known previous comparison, refresh both tips and start with the delta. Revisit each prior objection, say what remains and whether your recommendation changed. If the earlier comparison is missing, give a fresh assessment and say so.
