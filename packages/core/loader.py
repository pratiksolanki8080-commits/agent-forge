from __future__ import annotations

from pathlib import Path
from typing import Optional
import re

import yaml

from packages.core.schema import Skill, SkillMeta

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.DOTALL)


def _parse_frontmatter(text: str) -> tuple[dict, str]:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}, text
    try:
        meta = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        meta = {}
    body = m.group(2).strip()
    return meta, body


def load_skill(path: str | Path) -> Skill:
    """Load a skill directory into a Skill object."""
    root = Path(path)
    if not root.is_dir():
        raise FileNotFoundError(f"Skill path is not a directory: {root}")

    forge_yaml = root / "forge.yaml"
    skill_md = root / "SKILL.md"

    if not forge_yaml.exists():
        raise FileNotFoundError(f"Missing forge.yaml in {root}")
    if not skill_md.exists():
        raise FileNotFoundError(f"Missing SKILL.md in {root}")

    with open(forge_yaml, "r", encoding="utf-8") as f:
        raw_meta = yaml.safe_load(f) or {}

    md_text = skill_md.read_text(encoding="utf-8")
    fm, body = _parse_frontmatter(md_text)

    # frontmatter overrides forge.yaml
    merged = {**raw_meta, **fm}
    meta = SkillMeta.model_validate(merged)

    return Skill(meta=meta, body=body, path=str(root.resolve()))


def find_skills(search_paths: list[str | Path]) -> list[Skill]:
    """Discover all valid skills under the given roots."""
    found: list[Skill] = []
    for root in search_paths:
        root = Path(root)
        if not root.exists():
            continue
        for candidate in root.rglob("forge.yaml"):
            skill_dir = candidate.parent
            try:
                found.append(load_skill(skill_dir))
            except Exception:
                continue
    return found
