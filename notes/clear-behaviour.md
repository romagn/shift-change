# What survives `/clear`

Measured 20 Dec 2026 on Claude Code 2.1.353. One run per test, one version only. Behaviour may differ on other versions.

| Test | Result |
|---|---|
| Background subagent across `/clear` | Kept running. `ListAgents` showed it in the new session, and its hand-backs reached it. |
| `SendMessage` to a finished agent, by ID, after `/clear` | Resumed it (worked on 2.1.353). |
| `ListAgents` | Shows in-session subagents (running, completed, killed). `claude agents --json` lists sessions only, not subagents. |
| `TaskStop` on an agent | `ListAgents` shows "killed"; its meta file says finished; the stop notice warns of unreviewed work. |
| Detached `nohup` job across `/clear` | Survived. |
| `run_in_background` Bash task across `/clear` | Survived, and its completion notice reached the new session. |

## Notes

- Agent meta files live in the session folder where the agent last ran: `~/.claude/projects/<project>/<sessionId>/subagents/`. A resumed agent gets new files in the new session's folder; the old copy stays. These files are undocumented, so do not treat them as a primary store.

## Not verified

- Whether an agent's first finish after `/clear` writes its files anywhere.
- `/tasks` visibility (interactive; not tested).
- A `SubagentStop` hook on kill.
- Any version other than 2.1.353.
