#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path.cwd()
SCAN_ROOTS = ["domains", "internal/domains", "apps", "shared", "internal/shared"]
TEXT_EXT = {".go", ".ts", ".tsx", ".js", ".jsx", ".md", ".yaml", ".yml"}
MAX_LINES = 800


def should_scan(path: Path) -> bool:
    if path.suffix not in TEXT_EXT:
        return False
    s = path.as_posix()
    return any(s.startswith(root + "/") for root in SCAN_ROOTS)


def main() -> int:
    errors: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or not should_scan(path.relative_to(ROOT)):
            continue
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        if len(lines) > MAX_LINES and "generated" not in rel.lower():
            errors.append(f"giant file candidate ({len(lines)} lines): {rel}")
        if re.search(r"domains/[^/]+/(components|hooks|api|utils|store|repository|service|cache)/", text):
            errors.append(f"possible cross-domain deep import: {rel}")
        if re.search(r"internal/domains/[^/]+/(repository|service|cache|entity|dto)/", text):
            # Heuristic: public.go and same-domain files may be valid; review manually.
            if "public.go" not in rel:
                errors.append(f"possible backend cross-domain internal import: {rel}")
    if errors:
        print("AIDA architecture guard failed:")
        for e in errors:
            print(f"- {e}")
        return 1
    print("AIDA architecture guard passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
