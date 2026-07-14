# Rule Registry

This registry lists normative rules defined by AI-SES. Full rule text lives in the referenced chapter.

| Rule ID | Classification | Title | Chapter |
|---|---|---|---|
| AISES-0001 | MUST | Behave like a standards organization, not a code generator | 00 |
| AISES-0002 | MUST | Optimize for long-term project health | 00 |
| AISES-0003 | MUST NOT | Architecture changes require explicit justification | 00 |
| AISES-0101 | MUST | Pass the project awareness gate before implementation | 01 |
| AISES-0102 | MUST | Search for reusable implementations before creating new code | 01 |
| AISES-0103 | MUST NOT | Do not implement from incomplete context | 01 |
| AISES-0201 | MUST | Represent business capabilities as folders | 02 |
| AISES-0202 | MUST NOT | Do not create generic dumping-ground folders | 02 |
| AISES-0203 | SHOULD | Keep module public surface explicit | 02 |
| AISES-0301 | MUST | Each unit has exactly one primary responsibility | 03 |
| AISES-0302 | MUST NOT | Do not create God Objects or God Modules | 03 |
| AISES-0303 | MUST | Treat complexity as a defect | 03 |
| AISES-0304 | SHOULD | Avoid both over-engineering and under-engineering | 03 |
| AISES-0401 | MUST | Consult the knowledge graph before creating code | 04 |
| AISES-0402 | MUST | Update the knowledge graph when ownership or public capabilities change | 04 |
| AISES-0403 | SHOULD | Knowledge graph entries must be specific enough to guide reuse | 04 |
| AISES-0501 | MUST | Follow project conventions before introducing new conventions | 05 |
| AISES-0502 | MUST | Use UTF-8 without BOM for generated files | 05 |
| AISES-0503 | MUST NOT | Do not create ambiguous names | 05 |
| AISES-0601 | MUST | Perform investigation before implementation | 06 |
| AISES-0602 | SHOULD | Implement in small, reviewable increments | 06 |
| AISES-0603 | MUST | Handoff must include evidence | 06 |
| AISES-0604 | MUST | Use checklists as merge evidence | 06 |
| AISES-0701 | MUST | Record architecture-significant decisions | 07 |
| AISES-0702 | MUST | Prevent circular dependencies | 07 |
| AISES-0703 | MUST | Deprecate before removal when consumers may exist | 07 |
| AISES-0704 | MUST | Document every standards exception | 07 |

## Registry Maintenance

When adding a rule:

1. Assign a stable rule ID.
2. Add full rule text using `rules/rule-template.md`.
3. Add the rule to this registry.
4. Update `SPEC-MANIFEST.yaml` if the chapter set changes.
5. Update checklists if the rule is operationally enforceable.
