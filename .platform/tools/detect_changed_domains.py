#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path


def changed_files() -> list[str]:
    if len(sys.argv) > 1:
        return [x for x in sys.argv[1:] if x.strip()]
    base = os.getenv("BASE_SHA") or os.getenv("GITHUB_BASE_SHA")
    head = os.getenv("HEAD_SHA") or os.getenv("GITHUB_SHA")
    try:
        if base and head:
            out = subprocess.check_output(["git", "diff", "--name-only", base, head], text=True)
        else:
            out = subprocess.check_output(["git", "diff", "--name-only", "HEAD~1", "HEAD"], text=True)
    except Exception:
        try:
            out = subprocess.check_output(["git", "diff", "--name-only"], text=True)
        except Exception:
            out = ""
    return [line.strip().replace("\\", "/") for line in out.splitlines() if line.strip()]


def main() -> int:
    files = changed_files()
    result = {
        "files": files,
        "apps": sorted({p.split("/")[1] for p in files if p.startswith("apps/") and len(p.split("/")) > 1}),
        "domains": sorted({
            p.split("/")[1] for p in files if p.startswith("domains/") and len(p.split("/")) > 1
        } | {
            p.split("/")[4] for p in files if p.startswith("apps/admin/src/domains/") and len(p.split("/")) > 4
        } | {
            p.split("/")[4] for p in files if p.startswith("apps/web/src/domains/") and len(p.split("/")) > 4
        } | {
            p.split("/")[4] for p in files if p.startswith("apps/api/internal/domains/") and len(p.split("/")) > 4
        } | {
            p.split("/")[4] for p in files if p.startswith("apps/worker/internal/domains/") and len(p.split("/")) > 4
        } | {
            p.split("/")[2] for p in files if p.startswith("internal/domains/") and len(p.split("/")) > 2
        }),
        "shared": any(p.startswith("shared/") or p.startswith("internal/shared/") for p in files),
        "tests": any(p.startswith("tests/") or p.endswith("_test.go") or ".test." in p or ".spec." in p for p in files),
        "platform": any(p.startswith(".platform/") or p.startswith(".ai-spec/") for p in files),
        "global": any(p in {"go.mod", "go.sum", "package.json", "pnpm-lock.yaml", "yarn.lock", "package-lock.json"} for p in files),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
