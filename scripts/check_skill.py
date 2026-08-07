#!/usr/bin/env python3
"""Dependency-free validation for the up-to-you Agent Skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT
SKILL_FILE = ROOT / "SKILL.md"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REFERENCE_RE = re.compile(r"\]\((references/[^)#]+)(?:#[^)]+)?\)")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        fail("SKILL.md must start with YAML frontmatter delimiter '---'.")

    try:
        end = next(i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration:
        fail("SKILL.md frontmatter is missing its closing '---' delimiter.")

    fields: dict[str, str] = {}
    for line in lines[1:end]:
        if not line or line[0].isspace() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"').strip("'")

    return fields, "\n".join(lines[end + 1 :]).strip()


def main() -> None:
    if not SKILL_FILE.exists():
        fail("Missing root SKILL.md")

    text = SKILL_FILE.read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)

    name = fields.get("name", "")
    description = fields.get("description", "")
    compatibility = fields.get("compatibility", "")

    if not name:
        fail("Frontmatter field 'name' is required.")
    if len(name) > 64 or not NAME_RE.fullmatch(name):
        fail("'name' must be <=64 chars and contain lowercase letters, digits, and hyphens only.")
    if name != "up-to-you":
        fail("Root skill name must be 'up-to-you'.")

    if not description:
        fail("Frontmatter field 'description' is required.")
    if len(description) > 1024:
        fail("'description' must be <=1024 characters.")
    if compatibility and len(compatibility) > 500:
        fail("'compatibility' must be <=500 characters.")
    if not body:
        fail("SKILL.md body must not be empty.")
    if len(text.splitlines()) > 500:
        fail("SKILL.md should stay at or below 500 lines.")

    nested_skills = [
        path.relative_to(ROOT)
        for path in ROOT.rglob("SKILL.md")
        if path != SKILL_FILE and ".git" not in path.parts
    ]
    if nested_skills:
        fail(f"Root SKILL.md must be the only skill entry point: {nested_skills}")

    for relative in REFERENCE_RE.findall(text):
        target = SKILL_DIR / relative
        if not target.exists():
            fail(f"Referenced file does not exist: {relative}")

    print("OK: root up-to-you skill structure and frontmatter are valid.")
    print(f"    lines: {len(text.splitlines())}")
    print(f"    description characters: {len(description)}")


if __name__ == "__main__":
    main()
