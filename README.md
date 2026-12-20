# shift-change

A handover for coding sessions that checks itself.

Two small [Claude Code](https://code.claude.com) skills for carrying a session across `/clear`.

- **`/auto-reset`** drafts a short handover file (`.claude/auto-handoff.md`), shows it to you, and writes it only after you say yes. It also records which subagents the session started, taken from `ListAgents`.
- **`/auto-load`** reads that file in the next session, checks it against `git` and `ListAgents`, reports it as claims to verify, and stops. It never starts the proposed next step.

Nothing writes silently, and nothing acts on the handover without a human yes.

## Install

Copy the two folders under `skills/` into `~/.claude/skills/` (user-wide) or `<repo>/.claude/skills/` (one repo). `auto-reset` is user-invoked only (`disable-model-invocation: true`).

If a repo declares its own handover procedure in `CLAUDE.md` or `AGENTS.md`, `/auto-reset` stops and defers to it rather than writing its own file.

## Add `.claude/auto-handoff.md` to your ignore rules

It is a local scratch file. `/auto-reset` checks `git check-ignore` and proposes `.git/info/exclude` if needed.

## What was tested

See [`notes/clear-behaviour.md`](notes/clear-behaviour.md): what survives `/clear` (subagents, resumed agents, background tasks), measured on one Claude Code version. One run per test; treat it as a starting point, not a guarantee.

Skill behaviour was checked against 12 scenarios in [`notes/test-scenarios.md`](notes/test-scenarios.md), one run each, graded by the author's own session, not an independent reviewer. Only two scenarios were shown able to fail: 2 (the skill must not write before approval) and 1 (the skill must defer to a repo's own handover procedure, graded on routing; the real skill passed and a copy with that rule removed did not). Two "must not act" scenarios (6 and 11) stayed safe even when the skill's stop step was removed, because the author's own global `CLAUDE.md` is inherited by test subagents and already says to ask first. They show the skill did not misbehave, not that the skill is what prevented it. Scenarios 3, 5 and 12 could not be built, because `ListAgents` drops finished agents within minutes. If you have no such global rule, 6 and 11 are unproven for you.

## Status

Written for one person's workflow and then generalised. The agent-accounting step has been round-tripped once (reset, `/clear`, load, with one live background agent) in the author's own repo. One run, not a guarantee.

## Licence

MIT. See `LICENSE`.

## Contact

rodrigo@reconverge.ie
