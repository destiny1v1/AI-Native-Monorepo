# 10 — Testing and Artifact Isolation

AIDA treats tests, mocks, fixtures, stories, and snapshots as first-class engineering artifacts, but not as default source context.

The purpose is not merely to make directories clean. The purpose is to enforce the **Minimum Context Principle**:

> AI should read only the minimum context required to complete the current task.

For most implementation tasks, AI does not need to read tests, mocks, fixtures, snapshots, or stories before understanding the production domain code.

## Testing Worlds

AIDA separates production context from testing and auxiliary artifacts:

```text
apps/       # runtime entry, routing, bootstrap
domains/    # business source code
shared/     # domain-neutral shared source code
tests/      # tests, mocks, fixtures, stories, snapshots, test utilities
```

For Go services:

```text
cmd/
internal/
  domains/
  shared/
tests/
```

## Recommended tests structure

```text
tests/
  unit/
    wallet/
      service/
        transfer/
          service_test.go
      components/
        balance-card/
          index.test.tsx
  integration/
    wallet/
  e2e/
    wallet/
  mocks/
    wallet/
      balance/
        index.ts
  fixtures/
    wallet/
      transfer/
        success.json
  stories/
    wallet/
      components/
        balance-card/
          index.stories.tsx
  snapshots/
    wallet/
      transfer/
```

## Mirror Structure

When using mirror mode, test paths mirror source paths.

Frontend source:

```text
domains/wallet/components/balance-card/index.tsx
```

Frontend test:

```text
tests/unit/wallet/components/balance-card/index.test.tsx
```

Go backend source:

```text
internal/domains/wallet/service/transfer/service.go
```

Go backend test:

```text
tests/unit/wallet/service/transfer/service_test.go
```

## Hybrid Strategy

AIDA supports two testing modes.

### Mode A — Mirror Mode

All tests and test artifacts live under `tests/` and mirror source paths.

Use this when the project strongly optimizes for AI context isolation.

### Mode B — Hybrid Mode

Small unit tests may live next to source files, especially in Go, while integration tests, E2E tests, mocks, fixtures, stories, and snapshots live under `tests/`.

Use this when ecosystem tooling compatibility is more important than maximum test isolation.

Even in Hybrid Mode, AI must not read colocated tests by default unless the task involves tests, behavior verification requires them, or a test failure must be debugged.

## Rule AIDA-1001 — Production source and heavy test artifacts are separated

**Classification:** MUST

### Rationale

Mocks, fixtures, stories, snapshots, E2E tests, and integration tests can multiply AI context size without helping most implementation tasks.

### Scope

Applies to frontend, backend, fullstack, mocks, fixtures, snapshots, Storybook stories, integration tests, E2E tests, contract tests, and test utilities.

### How to apply

Keep heavy test artifacts under `tests/`. Do not scatter mock, fixture, story, or snapshot files throughout production source directories.

### Examples

- `tests/fixtures/wallet/transfer/success.json`
- `tests/mocks/wallet/balance/index.ts`
- `tests/stories/wallet/components/balance-card/index.stories.tsx`
- `tests/integration/wallet/transfer/transfer_test.go`

### Counterexamples

- `domains/wallet/components/balance-card/mock.ts`
- `domains/wallet/components/balance-card/index.stories.tsx`
- `domains/wallet/service/transfer/fixtures/success.json`
- `__snapshots__` directories scattered across source folders.

### Possible Exceptions

- Frameworks may generate local snapshots or stories, but the project should configure them to use centralized locations when practical.
- Very small libraries may colocate simple stories if documented.

### Review Checklist

- Are mocks, fixtures, stories, and snapshots outside production source?
- Did the change avoid polluting source directories with heavy test artifacts?
- Is the testing artifact discoverable through mirror structure?

## Rule AIDA-1002 — AI does not read tests by default

**Classification:** MUST

### Rationale

For most implementation tasks, reading tests first increases token usage and may distract AI with mocks, historical assertions, and fixtures before it understands production code.

### Scope

Applies to AI investigation, implementation, refactoring, debugging, and review.

### How to apply

AI starts from production domain code. AI reads tests only when:

1. The user explicitly asks to add or modify tests.
2. The task is bug reproduction or test failure debugging.
3. Verification fails and the failing test must be inspected.
4. The test defines the only available contract for undocumented behavior.

### Examples

- Wallet implementation task: read `domains/wallet` or `internal/domains/wallet`, not `tests/wallet`.
- Test failure task: read the failing test path and the matching source path.
- Add test task: read the mirror source path and matching test path.

### Counterexamples

- Reading all `*_test.go` files before modifying one Go service.
- Reading every `*.test.tsx` before changing one React component.
- Loading all fixtures before understanding production logic.

### Possible Exceptions

- Test-driven development tasks may start from tests when explicitly requested.
- Legacy systems with no documentation may require tests as behavior documentation.

### Review Checklist

- Did AI avoid tests during initial source investigation?
- If tests were read, was the reason stated?
- Did AI read only the matching test scope rather than all tests?

## Rule AIDA-1003 — Test paths mirror source paths

**Classification:** SHOULD

### Rationale

Mirror structure makes tests easy to find without colocating them inside production context. It preserves deletion and navigation benefits while reducing default AI context size.

### Scope

Applies to unit tests, integration tests, E2E tests, mocks, fixtures, stories, snapshots, and test utilities.

### How to apply

Use the same domain and subpath under `tests/` as the source path under `domains/` or `internal/domains/`.

### Examples

- Source: `domains/wallet/components/balance-card/index.tsx`
- Test: `tests/unit/wallet/components/balance-card/index.test.tsx`
- Source: `internal/domains/wallet/service/transfer/service.go`
- Test: `tests/unit/wallet/service/transfer/service_test.go`

### Counterexamples

- `tests/wallet_test.go` containing all wallet tests.
- `tests/misc/user_and_wallet.test.ts`.
- Test files grouped by technology but not domain.

### Possible Exceptions

- Cross-domain integration tests may live under `tests/integration/<scenario>/`.
- E2E tests may be organized by user journey if the journey crosses many domains.

### Review Checklist

- Can the matching test path be predicted from the source path?
- Is the test still domain-owned?
- Are cross-domain tests explicitly marked as integration or E2E?

## Rule AIDA-1004 — Go unit test colocation is allowed but not default AI context

**Classification:** MAY

### Rationale

Go tooling naturally supports colocated `*_test.go` files. For Go teams, forcing all unit tests into mirror mode may reduce ecosystem compatibility.

### Scope

Applies to Go unit tests.

### How to apply

Teams may colocate small Go unit tests next to source files. However, AI must still ignore `*_test.go` during initial implementation unless tests are explicitly relevant.

### Examples

- `internal/domains/wallet/service/transfer/service.go`
- `internal/domains/wallet/service/transfer/service_test.go`

### Counterexamples

- Large integration tests colocated next to service code.
- Fixtures and mocks scattered through Go source folders.
- AI reading every `*_test.go` before modifying one source file.

### Possible Exceptions

- Mirror Mode may move Go unit tests under `tests/unit/` if the project config supports it.
- Generated tests may follow generator conventions if isolated.

### Review Checklist

- Is the colocated test small and unit-level?
- Are heavy fixtures and mocks outside source?
- Did AI avoid reading colocated tests unless needed?

## Rule AIDA-1005 — Stories, mocks, fixtures, and snapshots are not production siblings

**Classification:** MUST NOT

### Rationale

Files such as `*.stories.tsx`, `*.mock.ts`, `*.fixture.ts`, and snapshots make production directories noisy and increase AI context by default.

### Scope

Applies to Storybook, mocks, fixtures, snapshots, test data, golden files, and visual regression artifacts.

### How to apply

Place these artifacts under `tests/stories`, `tests/mocks`, `tests/fixtures`, and `tests/snapshots`, with mirror paths.

### Examples

- `tests/stories/shared/ui/button/index.stories.tsx`
- `tests/mocks/wallet/balance/index.ts`
- `tests/fixtures/order/create/success.json`
- `tests/snapshots/wallet/transfer/`

### Counterexamples

- `shared/ui/button/Button.stories.tsx`
- `domains/wallet/api/mock.ts`
- `domains/order/fixtures/create.json`
- `domains/wallet/__snapshots__/`

### Possible Exceptions

- Framework hard constraints may require local placement; document the exception and exclude those files from AI default reads.

### Review Checklist

- Are non-production artifacts isolated under `tests/`?
- Are artifact paths mirrored by domain?
- Is tooling configured to find centralized artifacts?
