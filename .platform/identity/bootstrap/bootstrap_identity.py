#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def parse_keyref(path: Path) -> dict[str, str]:
    data: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if ":" in line and not line.startswith(" ") and not line.strip().startswith("#"):
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip()
    return data


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--environment", default="production")
    parser.add_argument("--role", default="readonly")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    identity_dir = ROOT / ".platform" / "identity" / args.environment / args.role
    if not identity_dir.exists():
        print(f"identity not found: {identity_dir}")
        return 1

    refs = sorted(identity_dir.glob("*.keyref"))
    if not refs:
        print(f"no keyrefs found in {identity_dir}")
        return 0

    for ref in refs:
        meta = parse_keyref(ref)
        provider = meta.get("provider", "")
        secret = meta.get("secret", "")
        target = meta.get("target", "")
        print(f"[identity] {args.environment}/{args.role}/{ref.name}: provider={provider} secret={secret} target={target}")
        if args.dry_run:
            continue
        if provider == "env" and secret and target:
            value = os.getenv(secret)
            if not value:
                print(f"  missing env secret: {secret}")
                continue
            target_path = ROOT / target
            target_path.parent.mkdir(parents=True, exist_ok=True)
            target_path.write_text(value, encoding="utf-8")
            try:
                target_path.chmod(0o600)
            except Exception:
                pass
            print(f"  wrote local credential: {target_path.relative_to(ROOT)}")
        else:
            print("  provider requires external resolver or CI runtime")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
