from __future__ import annotations

from typing import Any, List, Optional

from pydantic import BaseModel, Field, field_validator
import re


SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)


class Author(BaseModel):
    name: str
    email: Optional[str] = None
    url: Optional[str] = None


class InputSpec(BaseModel):
    name: str
    type: str = "string"
    required: bool = False
    description: str = ""


class OutputSpec(BaseModel):
    name: str
    type: str = "markdown"


class SkillMeta(BaseModel):
    name: str
    version: str
    description: str
    license: str = "MIT"
    authors: List[Author] = Field(default_factory=list)
    triggers: List[str] = Field(default_factory=list)
    inputs: List[InputSpec] = Field(default_factory=list)
    outputs: List[OutputSpec] = Field(default_factory=list)
    depends_on: List[str] = Field(default_factory=list)
    tags: List[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("name")
    @classmethod
    def name_kebab(cls, v: str) -> str:
        if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", v):
            raise ValueError("name must be kebab-case (a-z0-9 and hyphens)")
        return v

    @field_validator("version")
    @classmethod
    def version_semver(cls, v: str) -> str:
        if not SEMVER_RE.match(v):
            raise ValueError("version must be valid semver")
        return v


class Skill(BaseModel):
    meta: SkillMeta
    body: str                          # markdown body of SKILL.md
    path: Optional[str] = None         # filesystem path if loaded from disk
