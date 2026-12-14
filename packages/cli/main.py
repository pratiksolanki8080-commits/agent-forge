#!/usr/bin/env python3
"""Agent Forge CLI — portable skills for every coding agent."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from packages.core.loader import load_skill, find_skills
from packages.core.validator import validate_skill
from packages.adapters import get_adapter


BANNER = """
⚒  Agent Forge — write once, run on every agent
"""


def cmd_init(args: argparse.Namespace) -> int:
    name = args.name
    target = Path(args.dir or ".") / name
    target.mkdir(parents=True, exist_ok=True)

    forge_yaml = f"""name: {name}
version: 0.1.0
description: TODO - one sentence description of this skill
license: MIT

triggers:
  - "{name}"

tags:
  - custom
"""
    skill_md = f"""---
name: {name}
version: 0.1.0
---

You are an expert assistant performing the task described by the skill name `{name}`.

Be precise, opinionated, and useful. Prefer clarity over cleverness.
"""

    (target / "forge.yaml").write_text(forge_yaml, encoding="utf-8")
    (target / "SKILL.md").write_text(skill_md, encoding="utf-8")
    (target / "examples").mkdir(exist_ok=True)
    (target / "tests").mkdir(exist_ok=True)

    print(f"Created skill scaffold at {target}")
    print("Edit SKILL.md and forge.yaml, then run: forge validate")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    path = Path(args.path or ".")
    try:
        skill = load_skill(path)
    except Exception as e:
        print(f"Failed to load skill: {e}", file=sys.stderr)
        return 1

    result = validate_skill(skill)
    if result.errors:
        print("Errors:")
        for e in result.errors:
            print(f"  ✗ {e}")
    if result.warnings:
        print("Warnings:")
        for w in result.warnings:
            print(f"  ⚠ {w}")
    if result.ok:
        print(f"✓ Skill '{skill.meta.name}@{skill.meta.version}' is valid")
        return 0
    return 1


def cmd_run(args: argparse.Namespace) -> int:
    path = Path(args.path or args.name)
    try:
        skill = load_skill(path)
    except Exception:
        # try resolve by name from common locations
        candidates = find_skills([
            Path.cwd() / "skills",
            Path.home() / ".forge" / "skills",
            Path(__file__).resolve().parents[2] / "skills",
        ])
        skill = next((s for s in candidates if s.meta.name == args.name), None)
        if skill is None:
            print(f"Skill not found: {args.name}", file=sys.stderr)
            return 1

    adapter = get_adapter(args.agent)
    output = adapter.render(skill)
    print(output)
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    roots = [
        Path.cwd() / "skills",
        Path.home() / ".forge" / "skills",
        Path(__file__).resolve().parents[2] / "skills",
    ]
    skills = find_skills(roots)
    if not skills:
        print("No skills found.")
        return 0
    for s in sorted(skills, key=lambda x: x.meta.name):
        print(f"{s.meta.name}@{s.meta.version}  —  {s.meta.description}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="forge", description="Agent Forge CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Create a new skill scaffold")
    p_init.add_argument("name")
    p_init.add_argument("--dir", default=".")
    p_init.set_defaults(func=cmd_init)

    p_val = sub.add_parser("validate", help="Validate a skill")
    p_val.add_argument("path", nargs="?", default=".")
    p_val.set_defaults(func=cmd_validate)

    p_run = sub.add_parser("run", help="Render a skill for a target agent")
    p_run.add_argument("name")
    p_run.add_argument("--agent", default="generic", help="Target agent adapter")
    p_run.add_argument("--path", default=None)
    p_run.set_defaults(func=cmd_run)

    p_list = sub.add_parser("list", help="List discovered skills")
    p_list.set_defaults(func=cmd_list)

    args = parser.parse_args(argv)
    print(BANNER)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
