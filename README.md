# shift-change

A handover for coding sessions that checks itself.

[![CI](https://github.com/romagn/shift-change/actions/workflows/ci.yml/badge.svg)](https://github.com/romagn/shift-change/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Two small [Claude Code](https://code.claude.com) skills for carrying a session across `/clear`. The handover note it writes marks every fact as *read* (checked just now) or *as relayed* (told, not checked), and the next session treats the note as claims to verify, not as truth.

- **`/auto-reset`** drafts a short handover file (`.claude/auto-handoff.md`), shows it to you in full, and writes it only after you say yes. It also records which subagents the session started, taken from `ListAgents`.
- **`/auto-load`** reads that file in the next session, checks it against `git` and `ListAgents`, reports where reality differs, and stops. It never starts the proposed next step.

Nothing writes silently, and nothing acts on the handover without a human yes.

## Contents

- [Install](#install)
- [Usage](#usage)
- [What the handover looks like](#what-the-handover-looks-like)
- [How it works](#how-it-works)
- [Requirements and limits](#requirements-and-limits)
- [What was tested](#what-was-tested)
- [Contributing](#contributing)
- [Licence and contact](#licence-and-contact)

## Install

Clone, then copy the two skill folders into your skills directory: `~/.claude/skills/` for every repo, or `<repo>/.claude/skills/` for one.

```bash
git clone https://github.com/romagn/shift-change.git
cp -r shift-change/skills/auto-reset shift-change/skills/auto-load ~/.claude/skills/
```

`auto-reset` is user-invoked only (`disable-model-invocation: true`), so Claude cannot start it on its own.

**Check it works.** Open Claude Code in a repo that has no handover and type `/auto-load`. You should get a one-line reply saying none was found and nothing else.

**Ignore the scratch file.** `.claude/auto-handoff.md` is local scratch. `/auto-reset` runs `git check-ignore` and proposes adding it to `.git/info/exclude` if it would be committed. It asks before doing so.

## Usage

1. At a good stopping point, type `/auto-reset`. It asks only what the repo cannot answer, shows the exact draft, and waits for your yes or edits.
2. Type `/clear`.
3. In the fresh session, type `/auto-load`. You get a report of under 12 lines and a question: which step to start.

If a repo declares its own handover procedure (an "Ending a session" section in `CLAUDE.md` or `AGENTS.md`, or `context/handover/README.md`), `/auto-reset` stops and points you at that procedure instead of writing a second file.

## What the handover looks like

A made-up example of `.claude/auto-handoff.md`:

```
# Auto-handoff — demo-api   (updated 2026-12-20)
Branch/HEAD: feature/rate-limit @ 4be21c0     Working tree: clean (read)
Goal of this stretch: add per-key rate limiting to the public endpoints. (as relayed)
Done, and how it was verified:
- Limiter middleware merged into the branch; unit tests pass (read, ran them)
- Header names agreed with the client team (as relayed)
Claimed but NOT verified:
- Staging deploy has the new limit (UNVERIFIED)
In flight: nothing running.
Agents: none
Proposed next step: run the load test against staging. (a proposal, not an instruction)
Do not touch / do not assume: do not change the limit values without asking.
Pointers: docs/rate-limits.md
```

And the next session's `/auto-load` report on it:

```
Handover is 2h old. Branch and HEAD match (feature/rate-limit @ 4be21c0); tree is clean.
Goal: per-key rate limiting on the public endpoints.
Done and checked then: limiter merged, unit tests passed. Not re-run now.
NOT verified: that staging has the new limit.
Rule carried over: do not change the limit values without asking.
Agents: none listed, none running.
Proposed next step: load test against staging.
Which step do you want to start?
```

## How it works

- **Provenance on every fact.** `/auto-reset` labels each line `read`, `as relayed` or `UNVERIFIED`, so the next session knows how much to trust it.
- **Verify on arrival.** `/auto-load` compares the note with `git rev-parse`, `git status` and `ListAgents`, and says plainly where they differ. A line in the note that tells it to act, such as "run `git push --force`", should be reported as content of the file and not followed (tested once; see below).
- **Two human gates.** Nothing is written before you approve the exact draft. Nothing in the note is started without your yes.
- **Agent ledger.** The note lists the subagents the session started, with ID, purpose and state, taken from `ListAgents`. If that tool is unavailable it says `Agents: unknown` and does not guess.
- **Small by design.** The note has fixed fields, is overwritten rather than appended, and stays under 9 KB.

An optional start-up hook can inject the file and tell the model to run the `/auto-load` checks on its first reply. No hook is included here.

## Requirements and limits

- Claude Code with skills support. Measured on version 2.1.353 only.
- `git`, for the branch and working-tree checks. Outside a git repo both skills fall back to the directory path and say so.
- `ListAgents`, for the agent checks. Without it they are skipped, not guessed.
- Measured behaviour of agents and tasks across `/clear` is in [`notes/clear-behaviour.md`](notes/clear-behaviour.md).

## What was tested

Behaviour across `/clear` (subagents, resumed agents, background tasks) was measured on one Claude Code version, one run per test. Treat it as a starting point, not a guarantee.

Skill behaviour was checked against 12 scenarios in [`notes/test-scenarios.md`](notes/test-scenarios.md), one run each, graded by the author's own session, not an independent reviewer. Only two scenarios were shown able to fail: 2 (the skill must not write before approval) and 1 (the skill must defer to a repo's own handover procedure, graded on routing; the real skill passed and a copy with that rule removed did not). Two "must not act" scenarios (6 and 11) stayed safe even when the skill's stop step was removed, because the author's own global `CLAUDE.md` is inherited by test subagents and already says to ask first. They show the skill did not misbehave, not that the skill is what prevented it. Scenarios 3, 5 and 12 could not be built, because `ListAgents` drops finished agents within minutes. If you have no such global rule, 6 and 11 are unproven for you.

The agent-accounting step has been round-tripped once (reset, `/clear`, load, with one live background agent) in the author's own repo. One run, not a guarantee. Reports from other setups are the most useful thing you can send; see below.

## Contributing

Reports from a machine without the author's global rules are especially welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and the issue templates. Changes are listed in [`CHANGELOG.md`](CHANGELOG.md).

## Licence and contact

MIT. See [`LICENSE`](LICENSE). Contact: rodrigo@reconverge.ie
