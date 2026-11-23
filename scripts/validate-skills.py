#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6.0"]
# ///
"""validate-skills.py - Check the skills and the plugin marketplace of this repository.

Every folder under skills/ must hold SKILL.md (frontmatter `name:` equal to the folder name and
a non-empty `description:`), README.md, LICENSE and NOTICE; an evals/evals.json, where present,
must follow the skill-creator schema. .claude-plugin/marketplace.json must name every skill
exactly once, through plugin entries whose `skills` paths exist.

Run with `uv run --script scripts/validate-skills.py`; exits 1 and lists every problem found.

Copyright 2026 Software GmbH. Licensed under the Apache License, Version 2.0; see LICENSE.
"""

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("SKILL.md", "README.md", "LICENSE", "NOTICE")
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
NAME = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def check_skill(skill: Path) -> list[str]:
    """Return the problems with one skill folder."""
    problems = [f"{skill.name}: missing {f}" for f in REQUIRED if not (skill / f).is_file()]
    if not (skill / "SKILL.md").is_file():
        return problems
    match = FRONTMATTER.match((skill / "SKILL.md").read_text(encoding="utf-8"))
    if not match:
        return [*problems, f"{skill.name}: SKILL.md has no YAML frontmatter"]
    meta = yaml.safe_load(match.group(1)) or {}
    if meta.get("name") != skill.name:
        problems.append(f"{skill.name}: frontmatter name {meta.get('name')!r} differs from the folder name")
    if not NAME.match(skill.name):
        problems.append(f"{skill.name}: folder name is not kebab-case")
    if not str(meta.get("description") or "").strip():
        problems.append(f"{skill.name}: frontmatter description is empty")
    evals = skill / "evals" / "evals.json"
    if evals.is_file():
        problems += check_evals(skill.name, evals)
    return problems


def check_evals(name: str, path: Path) -> list[str]:
    """Return the problems with a skill's evals.json."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{name}: evals.json is not valid JSON ({exc})"]
    problems = []
    if data.get("skill_name") != name:
        problems.append(f"{name}: evals.json skill_name is {data.get('skill_name')!r}")
    ids = [e.get("id") for e in data.get("evals", [])]
    if not ids:
        problems.append(f"{name}: evals.json has no evals")
    if len(ids) != len(set(ids)) or not all(isinstance(i, int) for i in ids):
        problems.append(f"{name}: evals.json ids must be unique integers")
    for entry in data.get("evals", []):
        for key in ("prompt", "expected_output"):
            if not str(entry.get(key) or "").strip():
                problems.append(f"{name}: eval {entry.get('id')} has no {key}")
        if not entry.get("expectations"):
            problems.append(f"{name}: eval {entry.get('id')} has no expectations")
    return problems


def check_marketplace(skills: set[str]) -> list[str]:
    """Return the problems with .claude-plugin/marketplace.json."""
    path = ROOT / ".claude-plugin" / "marketplace.json"
    if not path.is_file():
        return ["missing .claude-plugin/marketplace.json"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"marketplace.json is not valid JSON ({exc})"]
    problems = [f"marketplace.json: missing {k}" for k in ("name", "owner", "plugins") if not data.get(k)]
    seen: dict[str, str] = {}
    for plugin in data.get("plugins", []):
        pname = plugin.get("name", "?")
        for rel in plugin.get("skills", []):
            target = (ROOT / rel).resolve()
            if not (target / "SKILL.md").is_file():
                problems.append(f"marketplace.json: plugin {pname} names {rel}, which holds no SKILL.md")
                continue
            if target.name in seen:
                problems.append(f"marketplace.json: {target.name} is in plugins {seen[target.name]} and {pname}")
            seen[target.name] = pname
    problems += [f"marketplace.json: skill {s} is in no plugin" for s in sorted(skills - seen.keys())]
    return problems


def main() -> int:
    """Validate every skill and the marketplace; print the problems."""
    skill_dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    problems = [p for skill in skill_dirs for p in check_skill(skill)]
    problems += check_marketplace({s.name for s in skill_dirs})
    for problem in problems:
        print(f"validate-skills: {problem}", file=sys.stderr)
    print(f"validate-skills: {len(skill_dirs)} skill(s), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
