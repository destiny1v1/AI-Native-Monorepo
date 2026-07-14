# 05 — Engineering Conventions

Conventions reduce cognitive load and make AI-generated changes predictable. Each project must define and enforce naming, folder, module, file, import, dependency, comment, documentation, encoding, formatting, Git, and review conventions.

## Convention Areas

- Naming conventions
- Folder conventions
- Module conventions
- File conventions
- Import conventions
- Dependency conventions
- Comment conventions
- Documentation conventions
- Encoding conventions
- Formatting conventions
- Git conventions
- Review conventions

## Encoding Rules

All source code, Markdown, JSON, YAML, configuration, and templates must use UTF-8 without BOM unless a platform explicitly requires otherwise.

Never generate files using ANSI, GBK, GB2312, UTF-16, or editor-default encodings.

Chinese comments are allowed when the team requires them, but the project must guarantee UTF-8 consistency across IDEs, Git, CI/CD, build tools, and artifact publishing. Otherwise, prefer English comments inside source code and place Chinese explanations in README or documentation.

## Rule AISES-0501 — Follow project conventions before introducing new conventions

**Classification:** MUST

### Rationale

Inconsistent naming and organization make projects harder for humans and AI agents to navigate.

### Scope

Applies to all code, tests, docs, configuration, commits, branches, and review artifacts.

### How to apply

Detect existing conventions from repository files and documented standards. Reuse them unless they conflict with higher-level architecture rules, in which case document the conflict.

### Examples

- Using existing test file naming patterns.
- Matching established import ordering and formatting.

### Counterexamples

- Adding a new naming style because it is personally preferred.
- Mixing `user_id`, `userId`, and `uid` for the same concept.

### Possible Exceptions

- A convention migration may introduce a new style if scoped, documented, and automated.
- Third-party generated code may follow generator conventions.

### Review Checklist

- Which conventions were identified?
- Does the change match nearby code?
- Are new conventions documented and justified?

## Rule AISES-0502 — Use UTF-8 without BOM for generated files

**Classification:** MUST

### Rationale

Encoding inconsistency causes mojibake, build failures, documentation corruption, and cross-platform collaboration problems.

### Scope

Applies to source code, Markdown, JSON, YAML, scripts, templates, generated project files, and CI configuration maintained by the team.

### How to apply

Write files as UTF-8 without BOM. Configure editors, `.editorconfig`, Git attributes, CI checks, and build tools to preserve UTF-8. Validate encoding in automation when practical.

### Examples

- `.editorconfig` declares `charset = utf-8`.
- CI rejects UTF-16 or GBK source files.
- Chinese documentation renders correctly on Windows, macOS, Linux, and web viewers.

### Counterexamples

- Saving Markdown as GBK.
- Generating JSON as UTF-16.
- Committing files with BOM that break scripts.

### Possible Exceptions

- Some Windows-specific resource files may require UTF-16 if the platform mandates it; document the exception.
- Vendored third-party files may retain upstream encoding if not modified.

### Review Checklist

- Are generated files UTF-8 without BOM?
- Do Chinese characters render correctly?
- Are editor and CI settings aligned?
- Are exceptions documented?

## Rule AISES-0503 — Do not create ambiguous names

**Classification:** MUST NOT

### Rationale

Ambiguous names hide responsibility and invite unrelated future changes.

### Scope

Applies to folders, files, classes, functions, variables, APIs, events, database tables, and configuration keys.

### How to apply

Use names that encode domain meaning, responsibility, and scope. Avoid `data`, `manager`, `handler`, `helper`, `common`, `misc`, and `utils` unless qualified by a precise domain concept.

### Examples

- `calculateInvoiceTax`
- `sessionTokenStore`
- `paymentProviderWebhookHandler`

### Counterexamples

- `doStuff`
- `dataHelper`
- `commonService`
- `manager.ts`

### Possible Exceptions

- Some framework patterns use `handler`; qualify the name with domain and event, such as `paymentWebhookHandler`.
- Short variable names may be acceptable for narrow mathematical or iterator scopes.

### Review Checklist

- Can a reader infer responsibility from the name?
- Would another team know where to add related code?
- Is the name consistent with project vocabulary?
