#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = [
    ".platform/README.md",
    ".platform/ai/permissions/ai-permission-model.yaml",
    ".platform/identity/manifest.yaml",
    ".platform/identity/production/readonly/policy.yaml",
    ".platform/identity/production/readonly/ssh.keyref",
    ".platform/deploy/production/connection.yaml",
    ".platform/deploy/production/README.md",
    ".platform/environments/production.env.example",
    ".platform/pipelines/policies/domain-aware-ci.yaml",
    ".platform/playbooks/README.md",
    ".platform/runtime/services.md",
    ".platform/security/secrets-policy.md",
    ".platform/security/readonly-ops-policy.md",
]
SECRET_NAMES = {"id_ed25519", "id_rsa", ".env", "production.env", "staging.env"}


def main() -> int:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"missing required platform file: {rel}")
    for path in (ROOT / ".platform").rglob("*"):
        if not path.is_file():
            continue
        if path.name in SECRET_NAMES and not path.name.endswith(".example"):
            errors.append(f"possible secret must not be committed: {path.relative_to(ROOT)}")
        data = path.read_bytes()
        if data.startswith(b"-----BEGIN OPENSSH PRIVATE KEY-----") or data.startswith(b"-----BEGIN RSA PRIVATE KEY-----"):
            errors.append(f"private key content detected: {path.relative_to(ROOT)}")
    if errors:
        print("AIDA platform validation failed:")
        for e in errors:
            print(f"- {e}")
        return 1
    print("AIDA platform validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
