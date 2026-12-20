# Changelog

All notable changes are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- README restructured: install and verify steps, usage, worked example of a handover and its load report, how it works, requirements and limits.
- `CONTRIBUTING.md`, issue templates, and a CI workflow that checks `SKILL.md` frontmatter, relative links and spelling.

## [0.1.0] - 2026-12-20

### Added
- `/auto-reset`: drafts `.claude/auto-handoff.md`, shows it in full, writes only after approval. Defers to a repo's own handover procedure. Records an agent ledger from `ListAgents`.
- `/auto-load`: reads the handover, checks it against `git` and `ListAgents`, reports in under 12 lines, and stops.
- `notes/clear-behaviour.md` and `notes/test-scenarios.md`: what was measured and tested, with its limits.
