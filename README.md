<div align="center">

# Agent Forge

**A portable format and CLI experiment for reusable AI-agent skills.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)]()
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?style=flat-square)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

*Define a skill once. Render it into the instruction format expected by different coding agents.*

</div>

## Why Agent Forge?

Agent tools often store reusable instructions in different formats. Agent Forge explores a small, human-readable skill package: metadata in YAML, instructions in Markdown, and a CLI to validate and render the package for a target agent.

## Skill package

```text
my-skill/
├── forge.yaml       # name, version, triggers, inputs, outputs
├── SKILL.md         # reusable instructions
├── examples/
└── tests/
```

Example metadata:

```yaml
name: code-review
version: 0.1.0
description: Review code for correctness and maintainability
license: MIT
triggers:
  - review this
tags:
  - code-quality
```

## Quick start

```bash
git clone https://github.com/pratiksolanki8080-commits/agent-forge
cd agent-forge
python -m venv .venv

# Windows
.venv\\Scripts\\activate

# macOS / Linux
source .venv/bin/activate

pip install -e .
```

Create and validate a skill:

```bash
forge init code-review
forge validate code-review
forge run code-review --agent claude
```

## Current implementation

- Pydantic models for author, input, output, and skill metadata.
- YAML / Markdown skill loading and discovery.
- Basic validation for names, semantic versions, descriptions, bodies, and triggers.
- CLI commands for `init`, `validate`, `run`, and `list`.
- Renderers for generic, Claude-style, Cursor-style, OpenCode, and Aider instructions.

## Adapter status

| Target | Current behavior |
|---|---|
| Generic | Basic Markdown rendering |
| Claude | Skill body with a small marker |
| Cursor | Markdown rules-style rendering |
| OpenCode | Frontmatter + Markdown body |
| Aider | Markdown body + usage instruction |
| Codex | Generic fallback renderer |
| Continue | Generic fallback renderer |

The fallback renderers are not native, fully tested integrations. The project currently renders instruction text; it does not install skills into external agents or invoke those agents.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## Scope and roadmap

This is an early CLI and format prototype, not yet a mature cross-agent standard or public package ecosystem.

Next steps:
- Add unit and end-to-end tests for loading, validation, and each renderer.
- Define compatibility fixtures for target agent formats.
- Implement skill dependencies and lockfiles.
- Add a reproducible evaluation suite for rendered skills.
- Improve packaging and release automation.

## Author

**Pratik Solanki** · [GitHub](https://github.com/pratiksolanki8080-commits) · [Email](mailto:pratiksolanki8080@gmail.com)

