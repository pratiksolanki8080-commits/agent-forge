# Philosophy

## Skills should be boring infrastructure

The highest-leverage work in the agent era is not inventing another agent framework.
It is making the good parts portable.

Every major coding agent currently forces developers to re-express the same knowledge in a slightly different shape. That is pure waste.

Agent Forge exists to remove that waste.

## Prefer text over code

A skill that is pure Markdown can be read, diffed, reviewed, and improved by anyone.
A skill that is a Python class or a TypeScript module creates a barrier.

We start with text. Code can come later as an optional escape hatch.

## Small spec > clever features

The moment the format needs a complex type system or a custom programming language, it has failed.

If a feature cannot be explained in one paragraph, it probably does not belong in v0.1.

## Local-first, registry-second

Everything must work with zero network calls.
A public registry is a convenience, never a requirement.

## Compatibility is the feature

The only metric that matters for this project is:

> How many different agents can run the same skill without modification?

Everything else is secondary.
