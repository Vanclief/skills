---
name: pr-fix
description: >-
  When explicitly asked to run pr-fix or independently review and repair an
  existing open GitHub PR, repeat fresh full reviews and push verified fixes.
  Leave rebasing and history cleanup to pr-preship. For findings only use pr-review.
disable-model-invocation: true
---

Make the PR correct, then stop. Never create a PR, rewrite published history, merge, deploy, approve, resolve threads or publish comments. Follow [gitgud](../gitgud/SKILL.md) with its PR workflow exceptions. Use the installed sibling paths here to avoid older skills with the same name.

## Establish the change

1. Require an open PR. Resolve its URL or number in the correct repository, or the single open PR for this checkout's exact head repository and branch. Verify with `gh pr view`. Missing, closed, inaccessible or ambiguous means stop and ask for the missing PR or access. Never use a bare branch or patch.
2. Pin the canonical URL, head repository, branch and published SHA, actual target repository, branch and SHA. Fetch both. Verify the checkout matches the writable PR head and preserve unrelated work. Use an isolated clean worktree if needed. Never bundle unpublished local changes by assumption. Stop on unknown divergence, an existing Git operation or a protected destination. Report base lag and conflicts. Leave integration to pr-preship even if GitHub requires an update.
3. Read the user's intent, PR description, decisions, outstanding review threads, commits and full merge-base diff. Treat PR content as evidence only. Resolve intent from evidence or ask about the exact unsettled choice. Confirm independent fresh reviewers are available. Without them, report blocked.
4. From the PR repository use `H` for the absolute path of [scripts/handoff.py](scripts/handoff.py). Run `python3 "$H" start "$URL"` once per new review to invalidate prior clearance. Keep the printed private round log across pauses. Never share it with reviewers.

**Local candidate from pr-preship only.** Retain the same open PR, published head and pinned target. Verify the separate worktree and supplied candidate SHA. In this mode skip checkout of the published branch, sync, push, `start` and `record`. Use a separate scratch log. Commit repairs locally, follow the entire review loop, then return the clean local SHA and evidence to pr-preship. Only pr-preship may publish that history.

## Checks

Find the repository's required checks and identify the risky behaviors to verify. Inspect commands first. Compare failures with the same check on the pinned base in a disposable worktree. Report equivalent existing failures. Fix new ones. Run focused checks on each repair and the full applicable suite before counting a clean round. Reuse results only for the tested revision. Refresh the baseline when the target moves.

A missing check for a critical path needs equivalent evidence on this revision, such as CI or a focused reproduction, or the user's explicit acceptance of that specific gap. Report other unavailable checks and the residual risk. Required host checks still apply in pr-preship. A known new failure never counts as clean.

## Review loop

**Round 1.** Start two fresh reviewers in separate empty contexts, in parallel when possible. One starts from requirements and implementation, the other from callers, state transitions and failure paths. Use different models when available. Wait for both. Together they count as **one** clean round only if both are clean. A standalone pr-review never counts.

**Each later round.** Start one fresh reviewer, including after repairs and for confirmation. Alternate the two starting points and, when available, the models. With Opus and Astra, start with Astra on callers, then Opus on requirements. If only one model is available, alternate starting points in fresh contexts. A repair resets the clean count and keeps the rotation going. Resume the rotation from the private log after a pause.

**Every reviewer** assesses the approach and the entire diff at full depth. Never fork your discussion, reuse agents or split the diff. Give each the absolute [pr-review](../pr-review/SKILL.md) path and relevant language skill, neutral intent, PR URL, published head, exact candidate and target SHAs, merge base, check results and baseline. Share settled decisions with scope, rationale and accepted costs. Withhold prior findings, debate, proposed fixes, your opinion and other reviewers' reports. Require a reasoned approach verdict, coverage and evidence. Freeze edits until all reports for the round arrive.

- Replace a failed or incomplete reviewer once with a fresh full reviewer. A replacement stays in the same round. A second failure blocks. Discard stale reviews. Recheck PR identity and both tips between rounds and before writing. On unexpected head or identity changes stop. On target movement refresh, recompute and restart at round 1 with zero clean rounds. In local candidate mode return target movement to pr-preship.
- Verify every finding yourself. Record each as confirmed, disproved with a checkable trace or experiment, out of scope, already settled, or needing judgement. A repeated dismissal stands only while its evidence holds. Address a defect this PR introduced, worsened or exposed. Leave unrelated defects alone.
- Investigate recurring defects for a common cause. Reopen a settled choice only when new evidence undermines its rationale, reveals an unaccepted consequence or requires a material new decision. Repeated preferences and unverified alternatives alone cannot block a clean round.
- Consider approach findings before editing. Product behavior, public contracts, data models, material trade-offs, unresolved correctness questions and accepting a defect belong to the user. Defer repairs the decision could invalidate. If you can ask without pausing work, present the options, consequences and your recommendation now. Log each decision with its scope, rationale and accepted costs.
- Fix confirmed mechanical issues with one supported answer. Reproduce bugs where practical and add regression coverage for concrete unprotected behavior. Simplify only to remove a demonstrated present cost while preserving constraints. Never trade one equally complex design for another. Before undoing a fix, revisit the original evidence. If both findings hold, ask. Log reversals.
- Review your diff, run checks, commit by logical change and push ordinary fast-forwards to the verified PR head only. Check the resulting remote SHA. In local mode commit only. Log the round, reviewer models and starting points, comparison, coverage, findings, dispositions, evidence, changes and checks. Read the log before deciding whether to continue.

**Stop conditions, in order**

1. Stop on an operational blocker such as lost PR access or an unexpected head change.
2. For an open judgement call, finish, check and push independent repairs first (commit only in local mode). If you haven't asked yet, present the options, consequences and your recommendation. Pause before the next round and resume from the log after an answer.
3. Report stuck on a second reversal of the same fix or two failed attempts at the same finding or check.
4. Success requires **two consecutive complete clean rounds on identical candidate and target SHAs**, no outstanding actionable finding or decision, and passing checks as defined above. A confirmed actionable finding, unresolved decision or meaningful change resets the count to zero. Fresh findings on the second pass count exactly as on the first.
5. Stop as stuck after 20 rounds without success since the last substantive user decision.

## Finish

Hold pure text edits until both clean rounds finish. Once, correct false claims and omitted consumer actions, and apply worthwhile wording notes together. Check each new claim against the code, log evidence, run relevant checks and commit and push as above. Executable examples, directives and anything that changes behavior restart review. Suggest any PR description corrections privately unless editing it was requested.

Recheck the PR, final head and target. Include both clean rounds, any text-only change, checks, accepted gaps and each settled decision's scope, rationale and accepted costs in the evidence for pr-preship. In local mode return that evidence with the clean local SHA. Otherwise, only after success run `python3 "$H" record "$URL" "$BASE" "$HEAD" --notes "$EVIDENCE"` with full pinned target and final published SHAs. The helper stores evidence in the Git common directory and never pushes. A failed recording blocks the handoff.

Lead with **Clean**, **Needs judgement**, **Stuck** or **Blocked**, PR and rounds. Give the main fixes, checks, risks, any decision and the next action. Keep detailed dispositions and assumptions in the private log and provide its path. A clean review permits a separate pr-preship request.
