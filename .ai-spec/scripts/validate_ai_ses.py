#!/usr/bin/env python3
"""Lightweight validator for AI-SES package structure and rule shape."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "SPEC-MANIFEST.yaml",
    "CHANGELOG.md",
    "chapters/00-core-standard.md",
    "chapters/01-project-awareness.md",
    "chapters/02-folder-first-architecture.md",
    "chapters/03-responsibility-and-complexity.md",
    "chapters/04-knowledge-graph.md",
    "chapters/05-engineering-conventions.md",
    "chapters/06-ai-workflow-and-review.md",
    "chapters/07-evolution-and-waivers.md",
    "chapters/08-aida-domain-architecture.md",
    "chapters/09-backend-and-context-isolation.md",
    "chapters/10-testing-and-artifact-isolation.md",
    "chapters/11-platform-cicd-delivery.md",
    "chapters/12-ai-operations-permission-model.md",
    "chapters/13-identity-zero-onboarding.md",
    "chapters/14-ai-native-monorepo-architecture.md",
    "rules/index.md",
    "rules/rule-template.md",
    "templates/KNOWLEDGE_GRAPH.yaml",
    "templates/MODULE.md",
    "templates/DOMAIN.md",
    "templates/BACKEND_DOMAIN.md",
    "templates/TESTING_POLICY.md",
    "templates/SERVER_PROFILE.md",
    "templates/PIPELINE_POLICY.md",
    "templates/PLAYBOOK.md",
    "templates/IDENTITY_MANIFEST.md",
    "templates/KEYREF.md",
    "templates/IDENTITY_BOOTSTRAP.md",
    "templates/DOMAIN_MANIFEST.md",
    "templates/ADR.md",
    "templates/API.md",
    "templates/AI_CONTEXT.md",
    "templates/EXCEPTION.md",
    "checklists/pre-implementation.md",
    "checklists/code-review.md",
    "checklists/domain-boundary-review.md",
    "checklists/backend-domain-review.md",
    "checklists/context-isolation-review.md",
    "checklists/testing-context-review.md",
    "checklists/cicd-review.md",
    "checklists/operations-permission-review.md",
    "checklists/identity-zero-onboarding-review.md",
    "checklists/monorepo-control-plane-review.md",
    "checklists/architecture-review.md",
    "checklists/ai-agent-runbook.md",
    "schemas/knowledge-graph.schema.json",
]

RULE_RE = re.compile(r"^## Rule (AISES-\d{4}) — (.+)$", re.MULTILINE)

REQUIRED_RULE_SECTIONS = [
    "### Rationale",
    "### Scope",
    "### How to apply",
    "### Examples",
    "### Counterexamples",
    "### Possible Exceptions",
    "### Review Checklist",
]


def read_utf8_no_bom(path: Path) -> str:
    data = path.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        raise ValueError(f"{path.relative_to(ROOT)} has UTF-8 BOM")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path.relative_to(ROOT)} is not valid UTF-8: {exc}") from exc


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")

    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".yaml", ".yml", ".json", ".py"}:
            continue
        try:
            text = read_utf8_no_bom(path)
        except ValueError as exc:
            errors.append(str(exc))
            continue

        if "chapters" in path.parts:
            matches = list(RULE_RE.finditer(text))
            for idx, match in enumerate(matches):
                start = match.start()
                end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
                block = text[start:end]
                if "**Classification:**" not in block:
                    errors.append(f"{path.relative_to(ROOT)} {match.group(1)} missing classification")
                for section in REQUIRED_RULE_SECTIONS:
                    if section not in block:
                        errors.append(f"{path.relative_to(ROOT)} {match.group(1)} missing {section}")

    if errors:
        print("AI-SES validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("AI-SES validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
