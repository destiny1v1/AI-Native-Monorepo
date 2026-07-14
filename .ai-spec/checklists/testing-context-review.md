# Testing Context Review Checklist

## AI Context

- [ ] AI did not read tests during initial production-code investigation.
- [ ] Any test read has a stated reason.
- [ ] AI read only matching tests, not all tests.

## Structure

- [ ] Heavy test artifacts are under `tests/`.
- [ ] Mocks are under `tests/mocks/`.
- [ ] Fixtures are under `tests/fixtures/`.
- [ ] Stories are under `tests/stories/`.
- [ ] Snapshots are under `tests/snapshots/`.
- [ ] Test paths mirror source paths where practical.

## Go

- [ ] Colocated `*_test.go` files are small unit tests only.
- [ ] Integration/E2E tests are not colocated with Go source.
- [ ] Heavy Go fixtures and mocks are not in production source directories.

## Frontend

- [ ] `*.stories.tsx` files are not colocated with production components unless explicitly waived.
- [ ] `*.mock.ts`, `*.fixture.ts`, and snapshots are outside production component folders.
