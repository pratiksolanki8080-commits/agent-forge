# Agent Forge

**The open standard for AI agent skills.**

Write a skill once. Run it on Claude Code, Cursor, OpenCode, Codex, Aider, Continue, and any agent that speaks the Forge protocol.

No more rewriting the same prompt for every tool. No more skills locked inside one vendor's ecosystem.

```bash
npx agent-forge init my-skill
npx agent-forge validate
npx agent-forge run my-skill --agent claude
```

---

## Why this exists

In 2025–2026 the agent ecosystem exploded:

- Claude Code, Cursor, OpenCode, Codex, Aider, Continue, Roo, Cline, Windsurf…
- Everyone ships their own way to package "skills", "rules", "memories", "tools"
- Developers rewrite the same high-quality prompts and workflows 6 times

**Agent Forge** is the thin, boring, portable layer that should have existed from day one.

It is not another agent framework.  
It is the **skill format + runtime + registry** that lets skills move freely.

---

## Core Ideas

| Principle | What it means |
|-----------|---------------|
| **Human-readable first** | Skills are Markdown + YAML frontmatter. You can read and edit them in any editor. |
| **Composable** | Skills can depend on other skills. No giant monolithic prompts. |
| **Versioned** | Semantic versioning + lockfiles. Reproducible agent behavior. |
| **Agent-agnostic** | One skill definition → adapters for every major coding agent. |
| **Local-first** | Everything runs on your machine. Optional registry for sharing. |
| **Tiny surface** | Intentionally small spec. Easy to implement, hard to bikeshed. |

---

## Quick Start

### 1. Install

```bash
npm install -g agent-forge
# or
pip install agent-forge
```

### 2. Create a skill

```bash
forge init code-review
```

This scaffolds:

```
code-review/
├── SKILL.md          # the actual skill (frontmatter + markdown)
├── forge.yaml        # metadata, inputs, outputs, dependencies
├── examples/         # few-shot examples the agent can see
└── tests/            # optional eval cases
```

### 3. Write the skill

`SKILL.md`:

```markdown
---
name: code-review
version: 0.1.0
description: Strict, senior-level code review focused on correctness and simplicity
triggers:
  - "review this"
  - "code review"
  - "/review"
---

You are a principal engineer doing a focused code review.

Rules:
- Prefer simplicity over cleverness
- Call out hidden complexity and future footguns
- Never praise style if correctness is weak
- Output in this exact structure:

## Summary
## Critical Issues
## Suggestions
## Questions
```

### 4. Run it on any supported agent

```bash
forge run code-review --agent claude
forge run code-review --agent cursor
forge run code-review --agent opencode
forge run code-review --agent aider
```

The CLI translates the skill into the native format each agent understands.

---

## Skill Format (v0.1)

A skill is just two files:

### `forge.yaml`

```yaml
name: code-review
version: 0.1.0
description: Senior-level code review skill
license: MIT

authors:
  - name: Pratik Solanki

triggers:
  - "review this"
  - "/review"

inputs:
  - name: diff
    type: string
    required: false
    description: Optional git diff or file contents

outputs:
  - name: review
    type: markdown

depends_on: []          # other skills this one builds on

tags:
  - code-quality
  - review
```

### `SKILL.md`

Markdown body that becomes the system / developer prompt.  
Frontmatter can override or extend `forge.yaml`.

That is the entire core format. Everything else is optional.

---

## Adapters (current)

| Agent | Status | Notes |
|-------|--------|-------|
| Claude Code | ✅ | Native skills + CLAUDE.md injection |
| Cursor | ✅ | .cursor/rules + project rules |
| OpenCode | ✅ | Native skill format |
| Aider | ✅ | Conventions + prompt file |
| Codex CLI | ✅ | Instruction files |
| Continue | ✅ | Custom context providers |
| Generic | ✅ | Plain system prompt + files |

New adapters are deliberately easy to add (see `src/adapters/`).

---

## Built-in Skills (starter pack)

Ship with a small set of high-signal skills so the tool is useful on day one:

- `code-review` — strict senior review
- `explain-code` — clear, layered explanation
- `write-tests` — focused test generation
- `refactor-safe` — minimal, behavior-preserving refactors
- `commit-message` — conventional, high-quality commits
- `debug-systematic` — structured debugging protocol
- `api-design` — REST/GraphQL design review

Install any of them with:

```bash
forge add code-review
forge add write-tests
```

---

## Architecture

```
agent-forge/
├── packages/
│   ├── core/           # skill schema, loader, validator, resolver
│   ├── cli/            # forge command
│   ├── adapters/       # one folder per agent
│   └── registry/       # local + optional remote skill index
├── skills/            # official starter skills
├── docs/
│   ├── SPEC.md         # the actual open specification
│   ├── ADAPTERS.md
│   └── PHILOSOPHY.md
└── examples/
```

---

## Roadmap

### v0.1 (current)
- [x] Skill format + validator
- [x] CLI (`init`, `validate`, `run`, `add`)
- [x] Adapters for major coding agents
- [x] Starter skill pack
- [x] Local skill resolution

### v0.2
- [ ] Skill dependencies + lockfile
- [ ] Simple eval harness (`forge test`)
- [ ] Official public registry (opt-in)
- [ ] VS Code / Cursor extension for browsing skills

### v0.3
- [ ] Multi-skill workflows (pipelines)
- [ ] Skill analytics (which skills actually help)
- [ ] Signed skills + provenance

---

## Comparison

| Project | What it is | Difference from Forge |
|---------|------------|-----------------------|
| mattpocock/skills | High-quality personal skills | Content, not a portable format |
| ECC / DeepSeek Harness | Agent performance systems | Full harnesses; Forge is only the skill layer |
| OpenClaw / Hermes | Personal agents | Full agents; Forge is the skill interchange format |
| LangChain tools | Code tools | Code-first; Forge is prompt+metadata first |

Forge is intentionally **narrow**. It only solves skill portability.

---

## Contributing

This project succeeds only if the format stays small and stable.

- New adapters are very welcome
- New official skills must be high-signal and well-documented
- Spec changes require discussion (see `docs/SPEC.md`)

```bash
git clone https://github.com/pratiksolanki8080-commits/agent-forge
cd agent-forge
npm install
npm test
```

---

## License

MIT

---

**Built by Pratik Solanki**  
Looking for internships / full-time roles in AI infra, agent systems, and developer tools.

If this saves you from rewriting the same skill for the fifth agent, consider starring the repo and opening an issue with the next adapter you need.
