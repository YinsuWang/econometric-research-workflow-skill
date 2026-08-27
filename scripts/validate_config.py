#!/usr/bin/env python3
"""Validate a project adapter for the econometric research workflow."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


REQUIRED_TOP_LEVEL = {
    "schema_version",
    "adapter_id",
    "study",
    "authoritative_sources",
    "data_policy",
    "causal_design",
    "specification_space",
}


def fail(message: str) -> int:
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    args = parser.parse_args()

    try:
        data = json.loads(args.config.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return fail(f"config not found: {args.config}")
    except json.JSONDecodeError as exc:
        return fail(f"invalid JSON: {exc}")

    if not isinstance(data, dict):
        return fail("top-level value must be an object")

    missing = sorted(REQUIRED_TOP_LEVEL - data.keys())
    if missing:
        return fail("missing top-level fields: " + ", ".join(missing))

    policy = data["data_policy"]
    if policy.get("master_immutable") is not True:
        return fail("data_policy.master_immutable must be true")
    if policy.get("raw_overwrite") is not False:
        return fail("data_policy.raw_overwrite must be false")

    controls = data["causal_design"].get("controls", {})
    if controls.get("p_value_selection") is not False:
        return fail("causal_design.controls.p_value_selection must be false")

    iv = data["causal_design"].get("iv", {})
    if iv.get("formal_approval_required") is not True:
        return fail("causal_design.iv.formal_approval_required must be true")

    space = data["specification_space"]
    for key in ("control_sets", "iv_candidates", "mechanisms", "estimators", "samples"):
        if key in space and not isinstance(space[key], list):
            return fail(f"specification_space.{key} must be a list")

    print(json.dumps({"status": "ok", "adapter_id": data["adapter_id"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
