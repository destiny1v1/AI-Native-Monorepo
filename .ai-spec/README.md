# AI Software Engineering Specification (AI-SES) v1.0.0

> 中文说明：这是面向 Cursor、Claude Code、OpenAI Codex、Gemini CLI、Windsurf 等 AI coding assistants 的长期工程“宪章”。它不是单个 prompt，也不是一次性代码生成指令，而是一套可版本化、可扩展、可审查、可长期维护的软件工程规范系统。

## Purpose

AI-SES defines how AI coding assistants should think, analyze, architect, review, refactor, document, and evolve software systems across their full lifecycle.

The specification optimizes for long-term project health rather than short-term code throughput.

## Primary Goal

The goal is **not** to make AI write code quickly.

The goal is to make AI behave like a combined:

- Principal Software Architect
- Tech Lead
- Senior Software Engineer
- Code Reviewer
- Maintainer
- Performance Engineer
- Security Engineer

Every decision must optimize for:

- Maintainability
- Scalability
- Readability
- Reusability
- Evolvability
- Simplicity
- Long-term project health

## How to Adopt in a Project

1. Copy this directory into a target repository, usually as `.ai-spec/` or `docs/ai-engineering-spec/`.
2. Fill in `templates/KNOWLEDGE_GRAPH.yaml` and keep it under version control.
3. Require every AI coding assistant to read, in order:
   - `SPEC-MANIFEST.yaml`
   - `chapters/00-core-standard.md`
   - `chapters/01-project-awareness.md`
   - `chapters/04-knowledge-graph.md`
   - `checklists/pre-implementation.md`
4. For every new module, create a module record from `templates/MODULE.md`.
5. For every architecture-significant decision, create an ADR from `templates/ADR.md`.
6. Run `scripts/validate_ai_ses.py` before publishing specification changes.

## Specification Layout

```text
ai-software-engineering-specification/
  README.md
  SPEC-MANIFEST.yaml
  CHANGELOG.md
  chapters/       # Independently maintainable normative chapters
  rules/          # Rule registry and rule authoring template
  schemas/        # Machine-readable schemas
  templates/      # Project adoption templates
  checklists/     # Operational gates for AI and humans
  examples/       # Concrete examples and counterexamples
  scripts/        # Lightweight validation utilities
```

## Normative Keywords

Rules are classified as:

- **MUST**: mandatory requirement. Non-compliance blocks implementation or merge unless a waiver exists.
- **SHOULD**: recommended requirement. Non-compliance requires written justification.
- **MAY**: optional practice. Use when beneficial.
- **MUST NOT**: forbidden behavior. Non-compliance is a defect unless explicitly waived.

## Minimum AI Assistant Operating Contract

Before implementing any feature, the AI assistant must:

1. Understand the existing architecture and folder structure.
2. Consult the project knowledge graph.
3. Search for existing modules, APIs, utilities, and business logic.
4. Explain whether new code is necessary.
5. Propose the smallest architecture-compatible change.
6. Implement in small, reviewable increments.
7. Verify with tests, static checks, and relevant review checklists.
8. Update documentation, knowledge graph, module records, and ADRs when needed.

## Compliance Levels

- **Level 0 — Informational:** Teams read the specification but do not enforce it.
- **Level 1 — Checklist Enforced:** Pre-implementation and code review checklists are required.
- **Level 2 — Repository Enforced:** Templates, ADRs, and knowledge graph updates are required in pull requests.
- **Level 3 — Automated Governance:** CI validates schema, encoding, architecture constraints, and rule compliance evidence.

## Design Principle

AI-SES should be treated like an RFC, ISO-style standard, or engineering handbook. It is modular, versioned, extensible, internally consistent, and designed to evolve over years.
