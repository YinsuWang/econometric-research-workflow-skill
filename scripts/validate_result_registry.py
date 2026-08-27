#!/usr/bin/env python3
"""Validate a JSONL specification-result registry."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


REQUIRED = {"spec_id", "status", "estimand", "specification"}
VALID_STATUS = {"pending", "completed", "failed", "unsupported", "blocked", "skipped"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", type=Path)
    args = parser.parse_args()

    seen: set[str] = set()
    errors: list[str] = []
    records = 0
    try:
        handle = args.registry.open("r", encoding="utf-8-sig")
    except FileNotFoundError:
        print(f"ERROR: registry not found: {args.registry}", file=sys.stderr)
        return 1

    with handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            records += 1
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"line {line_number}: invalid JSON: {exc}")
                continue
            if not isinstance(record, dict):
                errors.append(f"line {line_number}: record must be an object")
                continue
            missing = REQUIRED - record.keys()
            if missing:
                errors.append(f"line {line_number}: missing {sorted(missing)}")
            spec_id = record.get("spec_id")
            if spec_id in seen:
                errors.append(f"line {line_number}: duplicate spec_id {spec_id}")
            seen.add(spec_id)
            if record.get("status") not in VALID_STATUS:
                errors.append(f"line {line_number}: invalid status {record.get('status')}")
            if record.get("status") in {"failed", "unsupported", "blocked", "skipped"} and not (
                record.get("failure_reason") or record.get("blocker")
            ):
                errors.append(f"line {line_number}: non-completed record needs failure_reason or blocker")
            if record.get("formal_approved") is True and not record.get("human_approval_ref"):
                errors.append(f"line {line_number}: formal_approved requires human_approval_ref")

    if errors:
        for error in errors:
            print("ERROR: " + error, file=sys.stderr)
        return 1
    print(json.dumps({"status": "ok", "records": records, "unique_specifications": len(seen)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
