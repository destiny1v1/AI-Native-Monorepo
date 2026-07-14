# 01 — Project Awareness

AI must build a complete working understanding of the project before implementing any feature. A change made without project awareness is a defect even if the code compiles.

## Required Awareness Areas

Before creating anything new, AI must understand:

- Architecture and architectural style.
- Folder structure and module boundaries.
- Existing domains, modules, shared services, utilities, and public APIs.
- Dependency graph and dependency direction.
- Coding, naming, formatting, testing, documentation, and review conventions.
- Existing reusable implementations for the requested capability.

## Rule AISES-0101 — Pass the project awareness gate before implementation

**Classification:** MUST

### Rationale

Most AI-caused defects come from implementing before understanding, which leads to duplicate logic, wrong ownership, inconsistent naming, and architecture drift.

### Scope

Applies to every non-trivial code, configuration, schema, API, or documentation change in a repository.

### How to apply

Perform a repository scan appropriate to the task: read the manifest, inspect top-level folders, identify relevant modules, search for existing implementations, read adjacent tests, and summarize findings before coding.

### Examples

- Before adding password reset, AI inspects auth, notification, user, and email modules.
- Before adding a date formatter, AI searches existing formatting utilities and UI components.

### Counterexamples

- Creating `resetPassword.ts` at the root after reading only the user story.
- Adding a new HTTP client without checking the platform client.

### Possible Exceptions

- Documentation-only typo fixes may use a reduced scan.
- Small local changes inside a file may rely on existing context if the owning module is already understood.

### Review Checklist

- Did AI inspect relevant folders and files?
- Did AI search for existing capabilities?
- Did AI state why new code is needed?
- Were tests and conventions reviewed?

## Rule AISES-0102 — Search for reusable implementations before creating new code

**Classification:** MUST

### Rationale

Duplicate business logic and duplicate utilities are expensive to detect later and create inconsistent behavior.

### Scope

Applies to business rules, API clients, validators, formatters, error handling, authentication, authorization, logging, metrics, and infrastructure helpers.

### How to apply

Search by domain terms, synonyms, file names, exported symbols, tests, API routes, and knowledge graph entries. Extend or reuse existing code when ownership matches.

### Examples

- Search `invoice`, `billing`, `payment`, and `charge` before creating billing logic.
- Inspect exports from shared modules before adding a helper.

### Counterexamples

- Creating `common/formatDate.ts` while `platform/date/format` already exists.
- Adding a second permissions checker in a feature folder.

### Possible Exceptions

- A new implementation is allowed when the existing one has a different semantic contract and the difference is documented.
- Temporary duplication during migration is allowed only with a removal plan.

### Review Checklist

- What searches were performed?
- What existing candidates were found?
- Why were they reused, extended, or rejected?
- Is temporary duplication tracked?

## Rule AISES-0103 — Do not implement from incomplete context

**Classification:** MUST NOT

### Rationale

Incomplete context causes hallucinated APIs, broken conventions, and incompatible architecture decisions.

### Scope

Applies when required files, domain meaning, ownership, runtime behavior, or public contracts cannot be determined from available context.

### How to apply

When context is missing, investigate further. If the information cannot be found, state the unknowns and make the smallest reversible change with explicit assumptions.

### Examples

- AI states: “The payment retry policy is not documented; I found only these tests, so I will add a narrow extension and mark the assumption.”
- AI asks for a missing API contract if it cannot be inferred.

### Counterexamples

- Assuming database schema fields without checking migrations.
- Inventing an event name that no producer emits.

### Possible Exceptions

- For throwaway scaffolding, assumptions may be used if clearly marked and isolated.
- A user may explicitly authorize an assumption with known risk.

### Review Checklist

- Are unknowns listed?
- Were reasonable investigations performed?
- Are assumptions localized and reversible?
- Is follow-up documentation created?
