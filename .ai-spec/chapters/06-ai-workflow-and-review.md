# 06 — AI Workflow and Review

AI assistants must follow a disciplined workflow. The workflow preserves context, prevents duplication, and makes changes reviewable.

## Standard Workflow

1. Intake: restate the requested outcome and constraints.
2. Investigate: inspect architecture, modules, tests, conventions, and knowledge graph.
3. Reuse search: find existing capabilities and decide reuse, extension, or new implementation.
4. Design: propose the smallest architecture-compatible change.
5. Plan: split work into reviewable steps.
6. Implement: make focused changes inside correct ownership boundaries.
7. Verify: run tests, static checks, and relevant validation.
8. Document: update knowledge graph, module records, ADRs, and durable context.
9. Handoff: summarize changes, risks, verification, and follow-ups.

## Rule AISES-0601 — Perform investigation before implementation

**Classification:** MUST

### Rationale

Investigation prevents wrong abstractions, duplicate code, and architecture violations.

### Scope

Applies to all feature work, bug fixes beyond trivial local changes, refactors, and architecture changes.

### How to apply

Inspect relevant files and summarize findings before editing. The investigation depth should match change risk.

### Examples

- AI reads existing service, tests, route definitions, and module docs before changing behavior.
- AI identifies the owning module before adding a new workflow.

### Counterexamples

- Editing the first file found by search without understanding call sites.
- Creating a new feature folder before checking existing domain modules.

### Possible Exceptions

- A one-line typo fix may skip detailed investigation.
- The user may provide sufficient context, but AI should still verify critical assumptions when possible.

### Review Checklist

- What was inspected?
- What architecture constraints were found?
- What reuse candidates exist?
- What risks remain?

## Rule AISES-0602 — Implement in small, reviewable increments

**Classification:** SHOULD

### Rationale

Large mixed changes hide defects and make review ineffective for both humans and AI.

### Scope

Applies to code, tests, migrations, documentation, and generated artifacts.

### How to apply

Separate mechanical refactors from behavior changes. Keep commits or change sets focused around one responsibility.

### Examples

- First move files with no behavior change, then update logic, then update docs.
- Add tests for a bug before changing the implementation.

### Counterexamples

- One massive diff that renames files, changes behavior, updates dependencies, and reformats everything.
- Mixing unrelated features in one change.

### Possible Exceptions

- Framework upgrades may require broad changes but should still be split by category where possible.

### Review Checklist

- Can each change be reviewed independently?
- Are mechanical and semantic changes separated?
- Is verification tied to each step?

## Rule AISES-0603 — Handoff must include evidence

**Classification:** MUST

### Rationale

A completion claim without evidence causes false confidence and forces future agents to rediscover state.

### Scope

Applies to AI final responses, pull request descriptions, review comments, and maintenance notes.

### How to apply

State what changed, why, where, how it was verified, what was not verified, and any follow-up risks or waivers.

### Examples

- Final response lists modified modules, tests run, and remaining assumptions.
- PR description links ADR and checklist results.

### Counterexamples

- Saying “done” without test results.
- Omitting that integration tests were not run.

### Possible Exceptions

- Exploratory drafts may mark verification as not applicable if no code was changed.

### Review Checklist

- Is verification evidence present?
- Are unknowns and skipped checks disclosed?
- Are follow-ups actionable?

## Rule AISES-0604 — Use checklists as merge evidence

**Classification:** MUST

### Rationale

Checklists make standards auditable and prevent AI from forgetting cross-cutting responsibilities.

### Scope

Applies to pull requests, AI-generated patches, architecture changes, refactors, and releases.

### How to apply

Attach or complete the relevant checklist. If an item does not apply, mark it N/A with a reason rather than deleting it.

### Examples

- A feature PR includes pre-implementation and code-review checklist results.
- An architecture PR includes ADR and dependency-cycle checklist evidence.

### Counterexamples

- Relying on reviewer memory for security and performance checks.
- Deleting checklist items that are inconvenient.

### Possible Exceptions

- Tiny documentation-only changes may use a reduced checklist.
- Emergency fixes may complete the checklist retrospectively under waiver.

### Review Checklist

- Which checklists apply?
- Are N/A items justified?
- Are failed items fixed or waived?
- Is evidence linked?
