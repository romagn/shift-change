#!/usr/bin/env python3
"""Offline checks for this repo. Standard library only.

1. Every skills/<dir>/SKILL.md has YAML frontmatter with `name` equal to the
   folder name and a non-empty `description`.
2. skills/auto-reset must set `disable-model-invocation: true` (it writes a
   file, so only the user may start it).
3. Every relative link in every Markdown file points at a file that exists.

Exit status is non-zero if any check fails. Run from anywhere.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: no YAML frontmatter")
        return {}
    fields: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def check_skills() -> None:
    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if not skill_files:
        errors.append("skills/: no SKILL.md files found")
    for path in skill_files:
        rel = path.relative_to(ROOT)
        fields = frontmatter(path)
        if fields.get("name") != path.parent.name:
            errors.append(f"{rel}: name {fields.get('name')!r} != folder {path.parent.name!r}")
        if not fields.get("description"):
            errors.append(f"{rel}: empty or missing description")
        if path.parent.name == "auto-reset" and fields.get("disable-model-invocation") != "true":
            errors.append(f"{rel}: must set disable-model-invocation: true")


LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)\)")


def check_links() -> None:
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        # Links inside fenced code blocks are examples, not links.
        text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
        for target in LINK.findall(text):
            if re.match(r"[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                continue  # external URL, mailto:, or in-page anchor
            file_part = target.split("#", 1)[0]
            if file_part and not (path.parent / file_part).exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link -> {target}")


def main() -> int:
    check_skills()
    check_links()
    for e in errors:
        print(f"FAIL {e}")
    if not errors:
        print("OK: skills frontmatter and relative links")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
