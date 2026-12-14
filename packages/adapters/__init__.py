from __future__ import annotations

from typing import Protocol

from packages.core.schema import Skill


class Adapter(Protocol):
    name: str

    def render(self, skill: Skill) -> str:
        ...


class GenericAdapter:
    name = "generic"

    def render(self, skill: Skill) -> str:
        header = f"# Skill: {skill.meta.name} v{skill.meta.version}\n\n"
        desc = f"> {skill.meta.description}\n\n"
        return header + desc + skill.body


class ClaudeAdapter:
    name = "claude"

    def render(self, skill: Skill) -> str:
        # Claude Code style: clear system-level instruction block
        return (
            f"<!-- agent-forge:{skill.meta.name}@{skill.meta.version} -->\n"
            f"{skill.body.strip()}\n"
        )


class CursorAdapter:
    name = "cursor"

    def render(self, skill: Skill) -> str:
        # Cursor rules format (markdown with frontmatter-ish header)
        return (
            f"# {skill.meta.name}\n\n"
            f"{skill.meta.description}\n\n"
            f"{skill.body.strip()}\n"
        )


class OpenCodeAdapter:
    name = "opencode"

    def render(self, skill: Skill) -> str:
        return (
            f"---\nname: {skill.meta.name}\nversion: {skill.meta.version}\n---\n\n"
            f"{skill.body.strip()}\n"
        )


class AiderAdapter:
    name = "aider"

    def render(self, skill: Skill) -> str:
        return (
            f"# {skill.meta.name}\n\n"
            f"{skill.body.strip()}\n\n"
            "Follow the instructions above precisely when this skill is active.\n"
        )


_ADAPTERS = {
    "generic": GenericAdapter(),
    "claude": ClaudeAdapter(),
    "cursor": CursorAdapter(),
    "opencode": OpenCodeAdapter(),
    "aider": AiderAdapter(),
    "codex": GenericAdapter(),  # fallback for now
    "continue": GenericAdapter(),
}


def get_adapter(name: str) -> Adapter:
    key = name.lower().strip()
    if key not in _ADAPTERS:
        raise ValueError(
            f"Unknown adapter '{name}'. Available: {', '.join(sorted(_ADAPTERS))}"
        )
    return _ADAPTERS[key]
