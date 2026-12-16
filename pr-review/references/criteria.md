# Review criteria

Read only. Leave source, index, checkout and external services untouched. Never install dependencies, emit patches or publish comments. Inspect tests and configuration before running existing checks. Use only disposable local outputs and test services. Skip anything that would update snapshots, source or lockfiles, use real credentials or touch shared systems. Attribute checks to the revision actually exercised.

Inventory all changed paths. Review in risk order, covering every material change. For generated or vendored changes, inspect the inputs, provenance and relevant output. Note omissions. Follow each behavior across callers, alternate entry points, state transitions, retries, failures and tests. Inspect compatibility, data migrations, rollout order, permissions, input handling, secrets and concurrency where affected. Compare what the change promises with what it actually does.

## Challenge the approach

Even when all tests pass, ask where the behavior belongs and which existing path could own it. Compare the chosen abstraction, state and dependencies with the simplest credible alternative. Trace both through real callers and constraints, including failure handling and rollout where relevant. Check why nearby code follows a pattern before recommending it.

An **Approach** finding needs a concrete cost or risk, a viable alternative, what it removes and what switching costs. For example, before recommending the existing job queue over a new retry worker, verify that it preserves any required per-customer ordering. An unverified shortcut is at most an open question and cannot by itself block a clean review.

Respect settled decisions within their stated scope. Revisit them only with evidence of a broken assumption, a consequence outside the accepted trade-off or a material new choice. Still report defects in the chosen implementation.

## Check the implementation

- **Defect** — Give a supported input or state, the violated contract and a concrete consequence. Try to disprove it using callers, guards, tests and the old behavior. Report what this change introduces, worsens or exposes. A code trace can be enough. Distinguish reproduction from inference.
- **Simplification** — Identify a present cost in understanding, debugging or changing the code. Name the branch, state, duplication, dependency or layer that could go away while preserving real constraints. Count the complexity introduced by the alternative. Taste, fewer lines and hypothetical needs are insufficient.
- **Coverage** — Name the nontrivial changed behavior or failure, why current checks miss it and what a regression test would observe. Skip generic requests for tests.
- **Documentation** — Flag a false statement or a missing change consumers must act on. If the promise is right and the implementation is wrong, flag the code. Skip wording preferences.

Group symptoms by root cause. Give all supported findings in impact order, anchored to the smallest relevant changed location. For each, give severity, scenario, evidence, consequence and a fix direction where supported. **Blocker** means serious harm or broken core behavior. **Should fix** covers other concrete defects, specific coverage gaps and justified design changes or simplifications. State consequential uncertainties separately with the evidence needed to resolve them. Skip praise, lint noise, speculative issues and quotas.
