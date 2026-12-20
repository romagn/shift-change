# Contributing

This is a small project, and the most useful contribution is a report of what happened on your setup.

## Reports

Use the issue templates. For a test report, say:

- your Claude Code version;
- whether you have a global `CLAUDE.md` with rules like "ask before acting" (it changes how the safety scenarios behave, see the README);
- which scenario from [`notes/test-scenarios.md`](notes/test-scenarios.md) you ran, and what you saw.

Do not paste a real handover file into an issue. It may contain paths, hostnames or secrets. Describe it, or make up an equivalent.

## Changes to the skills

- A change to a `SKILL.md` should come with the scenario that shows why. If no scenario covers it, add one to `notes/test-scenarios.md`.
- A "must not act" scenario should be run against a copy of the skill with the stop step removed. If the copy also passes, the scenario cannot fail and proves nothing.
- Keep claims in the README to what the tests show.

## Before you open a PR

```bash
python3 scripts/check_repo.py
```

It checks `SKILL.md` frontmatter and relative links, and CI also runs a spell check.
