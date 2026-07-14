# 03 — Responsibility and Complexity

Every layer must have exactly one primary responsibility.

```text
Project
  -> Domain
    -> Module
      -> Folder
        -> File
          -> Class
            -> Function
              -> Variable
```

Complexity is considered a software defect. Some complexity is essential, but accidental complexity must be continuously minimized.

## Default Complexity Budgets

Teams may tune these by language and framework, but deviations should be intentional.

| Dimension | Recommended Budget | Hard Concern |
|---|---:|---:|
| File length | 200–400 lines | 600+ lines |
| Giant file threshold | forbidden in normal source | 1000+ lines |
| Function length | 10–40 lines | 80+ lines |
| Class length | 100–250 lines | 500+ lines |
| Constructor dependencies | 0–5 | 8+ |
| Cyclomatic complexity | <= 10 | 15+ |

## Rule AISES-0301 — Each unit has exactly one primary responsibility

**Classification:** MUST

### Rationale

Multiple responsibilities increase cognitive load, testing difficulty, coupling, and change risk.

### Scope

Applies to domains, modules, folders, files, classes, functions, and variables.

### How to apply

Name the unit after its primary responsibility. If the name requires “and”, `misc`, `manager` without domain meaning, or unrelated terms, split the unit or clarify ownership.

### Examples

- `auth/session` owns session lifecycle.
- `billing/tax/calculateTax` calculates tax and delegates persistence elsewhere.

### Counterexamples

- `UserManager` handling users, payments, emails, and permissions.
- A function that validates input, writes a database record, sends email, and formats UI output.

### Possible Exceptions

- Small orchestration functions may coordinate multiple responsibilities if they do not implement those responsibilities.
- Facade modules may expose multiple operations while delegating each responsibility to owned submodules.

### Review Checklist

- Can the responsibility be stated in one sentence?
- Does the unit have one reason to change?
- Are orchestration and implementation separated?

## Rule AISES-0302 — Do not create God Objects or God Modules

**Classification:** MUST NOT

### Rationale

God Objects centralize unrelated responsibilities and become bottlenecks for changes, tests, and ownership.

### Scope

Applies to classes, services, modules, stores, controllers, repositories, and files.

### How to apply

Split broad objects by domain responsibility, lifecycle, data ownership, or workflow. Keep orchestration thin and delegate specialized behavior.

### Examples

- `OrderPricingService`, `OrderFulfillmentService`, and `OrderCancellationService` instead of one `OrderService` with all behavior.
- A controller delegates to use cases instead of containing business rules.

### Counterexamples

- `AppService` with authentication, billing, search, notifications, and analytics.
- `store.ts` with unrelated state and actions for the entire app.

### Possible Exceptions

- A composition root may wire many dependencies but should not implement business logic.
- A facade may provide a convenience API if internals remain separated and documented.

### Review Checklist

- Does the object own unrelated reasons to change?
- Can it be tested in focused units?
- Can separate teams change independent concerns safely?

## Rule AISES-0303 — Treat complexity as a defect

**Classification:** MUST

### Rationale

Unmanaged complexity slows delivery, increases bugs, and makes AI context reconstruction unreliable.

### Scope

Applies to implementation, architecture, dependencies, test setup, build configuration, and documentation structure.

### How to apply

When a change increases complexity, justify why the complexity is essential. Prefer decomposition, clearer naming, smaller interfaces, and removal of dead paths.

### Examples

- A complex retry policy includes rationale, tests, and documentation because the domain requires it.
- A large file is split by workflow and data ownership.

### Counterexamples

- Adding abstraction layers because they might be useful someday.
- Leaving a 1200-line file because it still works.

### Possible Exceptions

- Performance-critical code may be less abstract if measured and documented.
- Generated code may exceed size budgets if excluded from manual maintenance.

### Review Checklist

- What complexity was introduced?
- Is it essential or accidental?
- Can it be decomposed?
- Are tests and docs proportional to complexity?

## Rule AISES-0304 — Avoid both over-engineering and under-engineering

**Classification:** SHOULD

### Rationale

Over-engineering adds unused abstractions; under-engineering ignores foreseeable change. Both damage long-term health.

### Scope

Applies to abstractions, module boundaries, configuration, dependency choices, public API design, and folder structure.

### How to apply

Match design investment to proven or highly likely needs. Prefer simple designs that leave clear extension seams without speculative frameworks.

### Examples

- Create a folder-first module with simple internals, not a plugin framework, for a new domain capability.
- Use an interface when there are multiple implementations or a clear testing seam.

### Counterexamples

- Building a rule engine for two `if` statements.
- Putting all payment logic into one file because the first version has one provider.

### Possible Exceptions

- Regulated or high-scale systems may justify stronger upfront architecture.
- Short-lived internal tools may use simpler structures if maintainers agree.

### Review Checklist

- What concrete change is being prepared for?
- Is the abstraction used now?
- Is future expansion possible without redesign?
- Is the simple path too limiting?
