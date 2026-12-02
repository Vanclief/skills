---
name: pr-tldr
description: >-
  Read-only summary of a pull request, branch, or diff with your opinion of
  it: what it does, why, how, and whether you agree with the why and the how.
  Use when a specific pull request, branch, or diff is the subject and the
  user asks for a TLDR or a summary of it, or whether you agree with it. Do
  not use when "TLDR" asks to shorten an earlier answer, or for a defect
  review (use pr-review).
---

Tell the user what the change does, why, and how, and whether you agree with the why and with the how, briefly enough that they can decide what to do with it in a minute. This is an opinion on whether the change should exist and whether it is built the right way. Where its defects are is a different question, and a request for that goes to pr-review.

## Boundaries

Do not edit files, change the checkout, or comment on the pull request. Read with shell, git, and gh; fetching refs is allowed. A focused read-only lookup in data or logs you already have access to is allowed, under that source's own rules. Run existing tests only when a verdict depends on the result, and say whether you ran them.

## Read it

Resolve what you are comparing. For a pull request, read its description, base, head, and diff (`gh pr view`, `gh pr diff`). For a branch, use the base the user names or its pull request's base; otherwise use the repository default and say you assumed it, or ask when another base is as likely, as with a stacked branch. Read the changes since the merge base (`git diff <base>...<head>`). Never assume the checkout is the change. Check the head against the base branch as it is now for conflicts and collisions, such as two migrations with the same number. When you cite a check or a review, say which revision or comparison it covered, as far as you can establish. If the head or the base has moved since, qualify any conclusion that rested on the old comparison. For a diff handed to you without its repository, work from the patch and name the missing context that affects a verdict.

Survey every changed path and group the paths by what changes. Read the code behind each distinct behaviour, and the code around it far enough to say what behaves differently afterwards. For generated or repetitive changes, read their source and enough of the output to see the pattern. If a part that could change a verdict is still unread, name it and qualify the verdict.

The description is the author's claim. Find the premise your verdict on the why depends on, and check it independently of the description:

- The code on the base shows what happened before the change. A report or an observation shows who actually met it.
- An issue or a decision record gives the reason. If it holds a proposal, check that someone accepted it before you call the rule decided.
- When the verdict turns on how often it happens or to whom, make a focused read-only lookup if you already have access. Give the count with its source, its window, and the date. If you cannot establish it, narrow the claim. A reason that stands without a count needs none.

Check that the diff does what the description says, and whether it does anything the description leaves out. Keep a figure from the description apart from one you measured. If the author gives no reason, say so before you judge the reason you infer.

## Judge it

Give the why and the how each a verdict: agree, agree with changes, disagree, or cannot say, which names the fact that would settle it. Give the reason in a sentence. When the change bundles decisions you judge differently, give each its own verdict. A product rule or a trade-off that belongs to the user gets none of the four, because it is theirs to decide: name the choice, who gains and who loses, whether it is recorded anywhere, and your lean. Do not agree to be agreeable, and do not invent a disagreement to look thorough.

For the how, trace the mechanism far enough to say why it works or where it falls short:

- Does it solve the stated problem, and would a smaller change?
- What happens to existing data, on a failure, during the deploy, and on a rollback?
- What must the next person who touches this code remember for it to stay right?

Each objection names the case, its consequence, and a direction for the fix. Stop when you can support both verdicts and name the limits that matter. Mention a defect you ran into, with its consequence; do not go looking for more.

## Write it

Use plain words. Put the result before the mechanism, and what changes for a person before what changes in the code. Name an identifier only where the user would search for it. Aim for one screen. Objections, decisions that are the user's, and people who will still need help earn more room.

1. **Opening:** what it is (number, author, base, size, state), then the whole answer in one sentence: what changes, and your verdict on the why and on the how.
2. **What:** only when one sentence cannot hold the behaviour, such as different rules for different people.
3. **Why**, with the verdict in the heading, or one per part when they differ: the problem, and the evidence you found for it.
4. **How**, with the verdict in the heading, or one per part when they differ: the approach in its few steps, then the objections, numbered, most serious first.
5. **What it does not fix:** the cases that stay as they were, and anyone still needing help by hand. Leave it out when there are none.
6. **State:** what you read and what you did not, who ran which checks, and what blocker or decision of the user's remains. Say whether you would merge it when the head, the base, and the evidence support an opinion.

Asked again later, read the head and the base again first: either may have moved.

For example, an opening with a split verdict: "PR #88 (Ana, into main, +310/−20, open). Support agents can now issue a refund without a manager. I agree they need it for small amounts, the limit is yours to set, and I would change the how: the limit is checked in the handler, so the nightly batch skips it."
