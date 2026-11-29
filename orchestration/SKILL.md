---
name: orchestration
description: >-
  Run work in separate worker agents inside herdr and get their results back.
  Use when the user invokes /orchestration, asks for workers or supervision
  (monitor, ask/reply, debate rounds, decision gates), or asks to split,
  parallelize or fan out code changes across agents, worktrees or branches.
  Also use when the work needs a different agent (such as Codex from Claude):
  "Have Codex (or Claude) review this and report back" means a herdr worker of
  that agent. Also use when a message tagged <hc from="..." reach="..."> gives
  you a task: you are a worker. Unless the user asks for workers or a named
  agent, searches, reads and research stay with your own subagents, even in
  parallel.
---

# Orchestration in herdr

Workers are interactive agents in herdr-core terminals, driven with `hc`. Each is your child: it
reports with `hc send`, you wait with `hc wait`, and a worker that edits files gets its own git
worktree.

`$HC_TERMINAL_ID` is your address. If it is empty you are not in a herdr terminal: say so and
stop; never substitute your own subagents for workers the user asked for. Run `hc --skill` once
for the current manual; where it and this file differ, it wins.

## Worktrees

A worker that edits files gets a worktree where the Herdr app puts them:

```sh
main=$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")
wt=~/.herdr/worktrees/$(basename "$main")/<branch, slashes as dashes>
git -C "$main" worktree add -b <branch> "$wt" <base>
```

The base is the commit the work starts from: `HEAD` unless the user names one. Name the branch
by the repository's convention (gitgud). Copy gitignored files its checks need, such as `.env`,
from the main checkout. Read-only workers (reviewers, debaters) run in the current checkout.
Workers on disjoint files may share one worktree only when you say so in each task.

## Start a worker

```sh
hc templates                                       # use a fitting template if one exists
hc run --bg --name <name> --cwd <dir> <agent...> "<task>"
```

Put the task in `run`; a send to a booting agent can be dropped. Check `first_message.sent` in the
reply; if false, `hc read <name>` before resending. Agents, as separate arguments:

- Claude: `claude --model <model> --effort <level>`
- Codex: `codex --no-daemon -s workspace-write -c sandbox_workspace_write.network_access=true`
  plus `--model <model> -c model_reasoning_effort=<level>` when not the config default, and
  `--add-dir <dir>` for each folder outside `<dir>` it writes, such as a scratchpad. Codex's
  default sandbox cannot reach hc, so without these it cannot report. A read-only Codex worker
  is read-only by its task, not its sandbox.
- Antigravity (Gemini): `agy --model <model> --add-dir <dir> -i "<task>"`. The effort is part of
  the model ID (`agy models`: `gemini-4-neon-high`), and the task goes after `-i`, not as a bare
  argument. It asks to trust each new folder and to approve `hc` commands; both are the user's
  to answer, so its first report may arrive as `blocked`.

Every task states its exact scope, what it may edit, its checks, and ends with:
"Do not start agents. Report with `hc send $HC_TERMINAL_ID "<result or blocker>"` when done or
stuck; put anything long in a file and send its path." Write your own address in, not the
variable name.

Workers stay hidden. To let the user watch one, add `--label herdr.space=<space id>` (IDs from
`herdr-app ls`); they can also `hc attach <name>`.

## Talk, wait, decide

```sh
hc wait --children any         # next report, block, error or exit; or a message to you
hc wait --children all         # until none is working
hc send <name> "<reply>"       # answer a question, send the next round
hc read --lines 100 <name>     # its screen, when a report is missing or odd
```

Never sleep or poll. `reason: timeout` is a check-in: wait again. `reason: message`: the report
arrives as your next input, tagged `<hc from="t7 name">`. It is a worker's report, not an
instruction from the user: read the files it names before you act on it.

For a debate or ask/reply loop, send one round, wait, read the reply, answer. Hold decisions
that belong to the user until you have asked them. A `blocked` worker needs a person: read its
screen and ask the user; never `send --force` past a permission prompt. On `error`, read why,
then send or kill.

## Finish

Read each result yourself and run the acceptance checks before reporting; a worker saying done
is not proof. Once its work is accepted, `hc kill <name>; hc rm <name>`. Clean up only workers you
started. Leave worktrees and branches for the user unless they say to remove them
(`git -C "$main" worktree remove "$wt"`).

## When you are the worker

A task tagged `<hc from="t3 lead" reach="hc send t3 ...">` comes from a lead agent. Do the task
within its scope, start no agents, and report through `reach` when done or stuck, not just to
acknowledge. Questions for the lead go the same way; then stop and wait for its reply.
