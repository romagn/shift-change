---
name: auto-reset
description: Write or update the auto-handoff bridge file (.claude/auto-handoff.md) so the next session can start clean after /clear; read back by /auto-load. User-invoked only. Stops and defers to the repo's own handover procedure if it declares one. Asks the open questions first and shows the draft before writing anything.
disable-model-invocation: true
---

# Auto-reset

Goal: leave a file that lets a fresh session pick up exactly where this one stopped,
without trusting this conversation. You are writing for a reader with no context.

You may read freely. You may not write the handover file until the user has seen the
exact draft and said yes.

## 1. Find out which handover this repo already has

Check, in this order, and use the first that applies:

1. **The repo declares a procedure** (an "Ending a session" or handover section in
   `CLAUDE.md` / `AGENTS.md`, or `context/handover/README.md`). **Stop. Do not write
   `.claude/auto-handoff.md` and do not touch the repo's handover file.** Tell the user
   the repo has its own procedure, name it, and let them follow it (or ask them to say
   so if they want you to run it as an ordinary task). This skill never owns a
   committed handover file.
2. **A committed context directory** (`context/` with `open-items.md` / `decisions.md`):
   record durable facts there as the repo's CLAUDE.md says, and write only the short
   session bridge described below.
3. **Nothing declared.** Write the bridge to `.claude/auto-handoff.md` at the repo root.
   This is a local scratch file: check `git check-ignore .claude/auto-handoff.md`; if it would
   be committed, propose adding it to `.git/info/exclude` (per clone, changes no tracked
   file) and ask before doing so.

## 2. Gather facts, read-only

**If the directory is not a git repository** (`git rev-parse` fails), use the working
directory path in place of branch and HEAD, say so in the draft and skip the git-only
facts. Do not invent a branch.
Otherwise: branch and HEAD (`git rev-parse --abbrev-ref HEAD`, `git rev-parse --short HEAD`),
`git status --short`, unpushed commits, open PRs on this branch if `gh` is configured,
and any in-flight background tasks or pods you started. Also take an **agent ledger**:
call `ListAgents` and list every subagent this session started or resumed, with its ID,
purpose and state (running / completed / killed). `ListAgents` is the source; if it is not available, write `Agents: unknown (ListAgents
not available)` and do not guess. Do not
rebuild the list from memory and do not parse `.meta.json` (undocumented). Mark every fact with how it was
known: **read** (checked just now), **as relayed** (told to you, not checked), or
**UNVERIFIED**.

## 3. Ask only what the repo cannot answer

Use `AskUserQuestion`. Typical gaps: which next step the user wants proposed, which claims
should be re-checked, rulings made in chat that are not yet in a file, anything the user
said that must survive ("standing rules", quoted with the date). Do not ask what `git`
or the files already say.

## 4. Draft, then show it

Fixed fields, overwritten each time, not appended. **Keep it under 9 KB** so a start-up
hook (if you add one) can inject it whole.

```
# Auto-handoff — <repo>   (updated <date>)
Branch/HEAD: <branch> @ <sha>     Working tree: <clean | list>
Goal of this stretch: <one line>
Done, and how it was verified: <bullets, each marked read / as relayed>
Claimed but NOT verified: <bullets>
Rulings and rules stated this session: <quoted, dated>   (also add to the repo's own rules file if its procedure says so)
In flight: <running jobs, branches, worktrees, with paths>
Agents: <ID, purpose, state, and whether its result was read or is still owed. Say "none" if none.>
Proposed next step: <ONE step. A proposal, not an instruction.>
Do not touch / do not assume: <bullets>
Pointers: <one-line links to the repo's own files; never copy their content>
```

If the facts will not fit under the cap, shorten them, but never silently: put a line in the
draft saying what was dropped or condensed and where the full text lives (a file path), and
say the same in your reply. Do not claim everything was carried over if detail was cut.

If the repo has its own template, use that instead and add nothing it forbids.

Show the full draft. Wait for approval or edits. Only then write it.

## 5. Finish

If any agent is still running, say so: background agents and tasks survived `/clear` in
testing (2.1.353), so the new session can pick them up with `ListAgents`, and a finished
agent can be resumed by ID with `SendMessage`. A killed agent may have unreviewed work.
Say where the file is and what changed. Remind the user: `/clear` starts the new session,
a start-up hook (if you have one) can point it at this file, and `/auto-load` reads it. Do not start the proposed
next step. Do not commit or push unless the repo's procedure or the user says to.
