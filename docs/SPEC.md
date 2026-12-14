# Agent Forge Skill Specification v0.1

Status: Draft (stable enough to implement)

## 1. Goals

- Human-readable and editable in any text editor
- Easy to implement an adapter for a new agent in < 1 day
- Composable and versioned
- No required runtime beyond reading files and producing a prompt / rule set

## 2. Skill Package Layout

A skill is a directory containing at least:

```
my-skill/
├── forge.yaml     # required
├── SKILL.md       # required
├── examples/      # optional
└── tests/         # optional
```

## 3. forge.yaml

```yaml
name: string                 # required, kebab-case recommended
version: string              # required, semver
description: string          # required, one sentence
license: string              # SPDX identifier, default MIT

authors:
  - name: string
    email: string            # optional
    url: string              # optional

triggers:                    # optional phrases that should activate the skill
  - string

inputs:                      # optional structured inputs
  - name: string
    type: string | number | boolean | file | diff
    required: boolean
    description: string

outputs:
  - name: string
    type: markdown | json | text

depends_on:                  # other skills (name@version or name)
  - string

tags:
  - string

metadata:                    # free-form key/value for adapters
  key: value
```

## 4. SKILL.md

- YAML frontmatter is optional but recommended
- Body is Markdown
- The body is the primary instruction text injected into the agent

Frontmatter fields, if present, override the same fields in `forge.yaml`.

## 5. Resolution Rules

When multiple skills match a trigger:

1. Exact name match wins
2. Higher version wins
3. User-local skills override registry skills
4. Explicit `forge run <name>` always wins

## 6. Adapter Contract

An adapter must:

1. Accept a resolved skill (parsed forge.yaml + SKILL.md body)
2. Produce the native configuration the target agent understands
3. Ideally support both:
   - one-shot injection (run once)
   - persistent install (write rules/skills into the project)

Adapters should never require network access to function.

## 7. Versioning

- Spec versions are independent of skill versions
- Breaking changes to the format increment the major version of the spec
- Tools MUST reject skills that declare a newer major spec than they support

## 8. Non-Goals (v0.1)

- Full agent runtime
- Tool calling protocol
- Memory / long-term state
- Marketplace payments
- Sandboxed code execution

These may appear in later versions, but the core skill format must remain simple.
