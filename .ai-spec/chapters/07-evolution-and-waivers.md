# 07 — Evolution and Waivers

Software systems must evolve without losing coherence. Refactoring, deprecation, architecture changes, and exceptions are governed work.

## Evolution Principles

- Preserve public contracts unless versioning or migration is planned.
- Separate behavior-preserving refactors from behavior changes.
- Make deprecations explicit and time-bound.
- Update knowledge graph and module records as architecture changes.
- Prefer incremental migration over risky rewrites.
- Treat exceptions as temporary, owned, and reviewed.

## Rule AISES-0701 — Record architecture-significant decisions

**Classification:** MUST

### Rationale

Future maintainers and AI agents need decision history to avoid repeating debates or reversing constraints accidentally.

### Scope

Applies to changes in architecture style, module boundaries, dependency direction, public APIs, data stores, frameworks, build systems, deployment topology, and cross-cutting services.

### How to apply

Create or update an ADR with context, decision, alternatives, consequences, migration plan, and links to affected modules and knowledge graph entities.

### Examples

- ADR for introducing an event bus.
- ADR for splitting `billing` into `invoice` and `payment` modules.

### Counterexamples

- Changing persistence technology only in code comments.
- Adding a public API without recording why it exists.

### Possible Exceptions

- Small internal implementation decisions may be recorded in module notes instead of full ADRs.
- Hotfixes may defer ADR completion with an expiring waiver.

### Review Checklist

- Is the decision architecture-significant?
- Is an ADR present?
- Are alternatives and consequences documented?
- Are affected graph entries linked?

## Rule AISES-0702 — Prevent circular dependencies

**Classification:** MUST

### Rationale

Circular dependencies make modules hard to test, deploy, refactor, and understand. They often indicate unclear ownership.

### Scope

Applies to source imports, package dependencies, service calls, runtime initialization, database ownership, and API contracts.

### How to apply

Define dependency direction by layer and domain ownership. Break cycles with extracted interfaces, events, ports/adapters, dependency inversion, or moving shared concepts to the correct owner.

### Examples

- `checkout` depends on the `billing` public API; `billing` does not import `checkout`.
- Domain modules depend on platform abstractions, not concrete infrastructure details.

### Counterexamples

- `user` imports `billing` while `billing` imports `user` internals.
- Two services require each other during startup.

### Possible Exceptions

- Temporary migration cycles may exist only under a documented waiver with deadline and automated detection.
- Test-only cycles may be allowed if they do not affect production architecture.

### Review Checklist

- Was dependency direction checked?
- Are cross-module imports through public APIs?
- Are cycles detected by tooling?
- Is any cycle waived and time-boxed?

## Rule AISES-0703 — Deprecate before removal when consumers may exist

**Classification:** MUST

### Rationale

Immediate removal breaks consumers and forces emergency fixes.

### Scope

Applies to public APIs, shared utilities, configuration keys, events, database fields, CLI commands, and documented extension points.

### How to apply

Mark deprecated items, provide replacements, define migration instructions, track consumers, and remove only after the deprecation window expires.

### Examples

- `oldCreateInvoice` is marked deprecated with `createInvoice` replacement and removal version.
- Knowledge graph uses a `deprecated_by` relationship.

### Counterexamples

- Deleting a shared utility because current tests pass.
- Renaming an event without notifying consumers.

### Possible Exceptions

- Private internals with no external imports may be removed immediately after verification.
- Security-critical removals may be immediate with emergency communication.

### Review Checklist

- Who consumes this?
- Is replacement documented?
- Is removal timeline defined?
- Is the knowledge graph updated?

## Rule AISES-0704 — Document every standards exception

**Classification:** MUST

### Rationale

Undocumented exceptions become permanent architecture erosion and make future AI agents normalize bad patterns.

### Scope

Applies to deviations from MUST, SHOULD, and MUST NOT rules, especially architecture, encoding, dependency, security, and module boundary rules.

### How to apply

Create an exception record using the template. Link it from affected code, ADR, PR, and knowledge graph where relevant. Every waiver must have an owner and expiration or review date.

### Examples

- A temporary circular dependency waiver expires in 30 days and names the owner.
- A UTF-16 resource file exception links the platform requirement.

### Counterexamples

- Leaving a TODO that says “fix later” without owner or date.
- Ignoring a MUST rule because the change is urgent.

### Possible Exceptions

- MAY rules do not require waiver when not used.
- A SHOULD deviation may be documented in PR text if low risk.

### Review Checklist

- Which rule is violated?
- Who owns remediation?
- When does it expire?
- Is risk accepted by the right authority?
