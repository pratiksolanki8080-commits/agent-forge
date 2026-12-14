from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from packages.core.schema import Skill


@dataclass
class ValidationResult:
    ok: bool
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)


def validate_skill(skill: Skill) -> ValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    if not skill.meta.name:
        errors.append("name is required")
    if not skill.meta.version:
        errors.append("version is required")
    if not skill.meta.description:
        errors.append("description is required")
    if len(skill.meta.description) > 200:
        warnings.append("description is longer than 200 characters")

    if not skill.body.strip():
        errors.append("SKILL.md body is empty")

    if len(skill.body) < 40:
        warnings.append("SKILL.md body is very short; consider adding more guidance")

    # basic trigger hygiene
    for t in skill.meta.triggers:
        if len(t) < 2:
            warnings.append(f"trigger '{t}' is very short")

    return ValidationResult(ok=len(errors) == 0, errors=errors, warnings=warnings)
