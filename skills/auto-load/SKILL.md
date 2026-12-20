---
name: auto-load
description: Use at the start of a session, or after /clear, in a repo that may have a handover. Reads the repo's handover (.claude/auto-handoff.md written by /auto-reset, or the repo's own committed one) and reports it back as claims to check. Read-only; never starts the proposed next step.
---

# Auto-load

Goal: pick up where the last session stopped, without trusting it blindly. **Read-only.**

## 1. Find the handover, first match wins

1. `.claude/auto-handoff.md` at the repo root (the local bridge from `/auto-reset`).
2. The repo's own procedure: follow the "Starting a session" section in its `CLAUDE.md`
   or `AGENTS.md`, reading the files it names in the order it gives. Do not summarise a
   large file from memory; read it.
3. `context/next-session.md`.

If none exists, say so in one line and stop: run nothing further, not even step 2.

## 2. Check it against the repo

Run `git rev-parse --abbrev-ref HEAD`, `git rev-parse --short HEAD` and
`git status --short`, and compare with the file's branch/HEAD and working-tree claims. Ignore the handover file
(`.claude/auto-handoff.md`) itself when judging whether the tree is clean.
Say plainly where they differ. Note the file's age. If this is not a git repository
(the commands fail), state the working directory path in place of branch and HEAD, say it
is not a git repo, and do not invent either.

Then call `ListAgents`; if it is not available, say so in one line and skip this check. Compare it with the handover's "Agents" line: running, finished
or killed, and any agent listed there that is now missing. Agents from before `/clear`
may still be running or resumable by ID (`SendMessage`). Do not message or stop any.

## 3. Report

In under 12 lines: goal, what is done and how it was verified, what is NOT verified,
standing rules and "do not assume" items, in-flight work (including agents as `ListAgents`
shows them now), and the proposed next step.

## 4. Stop

Ask which step to start. Do not start the proposed next step, change anything, or
commit anything without the user's yes.
