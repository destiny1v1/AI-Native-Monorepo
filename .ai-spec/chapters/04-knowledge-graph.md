# 04 — Project Knowledge Graph

The project must maintain a knowledge graph that records business domains, module ownership, public APIs, dependencies, shared utilities, reusable components, shared services, and infrastructure.

The knowledge graph is a living engineering artifact, not decorative documentation.

## Required Entity Types

- Project
- Domain
- Module
- Public API
- Shared utility
- Reusable component
- Shared service
- Infrastructure capability
- Data contract
- External dependency
- Owner
- ADR
- Exception or waiver

## Required Relationship Types

- `owns`
- `depends_on`
- `exposes`
- `consumes`
- `implements`
- `replaces`
- `deprecated_by`
- `governed_by`
- `tested_by`

## Rule AISES-0401 — Consult the knowledge graph before creating code

**Classification:** MUST

### Rationale

Without a shared project map, AI will recreate existing capabilities and violate ownership boundaries.

### Scope

Applies to new features, refactors, integrations, public APIs, shared utilities, and architecture changes.

### How to apply

Read the knowledge graph, identify relevant domains and modules, inspect their module records, and check whether the requested capability already exists or belongs to an existing owner.

### Examples

- Before adding SMS notifications, AI checks whether `notification` owns channel delivery and whether `infrastructure/sms` exists.
- Before adding a validation helper, AI checks shared utility entities.

### Counterexamples

- Creating `smsClient.ts` inside a feature without checking infrastructure ownership.
- Adding a new utility package while a shared capability is registered.

### Possible Exceptions

- If a repository has no knowledge graph yet, create a minimal one as part of the first governed change.
- For tiny local changes, consult only relevant graph entries.

### Review Checklist

- Was the knowledge graph read?
- Was ownership identified?
- Were reusable capabilities considered?
- Does the change update the graph if needed?

## Rule AISES-0402 — Update the knowledge graph when ownership or public capabilities change

**Classification:** MUST

### Rationale

A stale knowledge graph is dangerous because it creates false confidence and misleads future AI agents.

### Scope

Applies when adding, removing, renaming, splitting, merging, or deprecating modules, public APIs, services, utilities, or dependencies.

### How to apply

Update the graph in the same change set as the code. Link ADRs and exceptions where applicable.

### Examples

- A new `billing/tax` module is added to the graph with owner, public APIs, dependencies, and tests.
- A deprecated API is marked with a `deprecated_by` relationship.

### Counterexamples

- Adding a public API without registering it.
- Moving a module but leaving graph paths unchanged.

### Possible Exceptions

- Temporary experimental branches may defer graph updates until code is proposed for merge.
- Generated modules may be summarized at package level if individual entries are too noisy.

### Review Checklist

- Did public surfaces change?
- Are owners and dependencies current?
- Are ADR links present?
- Will future AI agents find this capability?

## Rule AISES-0403 — Knowledge graph entries must be specific enough to guide reuse

**Classification:** SHOULD

### Rationale

Vague entries cannot prevent duplication because they do not describe semantics, ownership, or public contracts.

### Scope

Applies to all graph entities maintained by humans or AI.

### How to apply

Include purpose, owner, location, public API, dependencies, lifecycle status, examples, and known non-goals for each significant module or shared capability.

### Examples

- `platform/date`: timezone-safe formatting and parsing; not billing settlement calendars.
- `auth/session`: session lifecycle; does not own role authorization.

### Counterexamples

- `utils`: miscellaneous helpers.
- `services`: backend stuff.

### Possible Exceptions

- Early-stage projects may start with coarse entries and refine them as modules stabilize.

### Review Checklist

- Can a new engineer know where to add a feature?
- Can AI decide whether to reuse or create code?
- Are non-goals explicit?
