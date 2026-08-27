#!/usr/bin/env python3
"""Generate a deterministic JSONL specification grid from a project adapter."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
from typing import Any


def canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def as_list(value: Any, default: list[Any]) -> list[Any]:
    return value if isinstance(value, list) and value else default


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--max-specs", type=int, default=10000)
    args = parser.parse_args()

    config = json.loads(args.config.read_text(encoding="utf-8-sig"))
    space = config["specification_space"]
    dimensions = {
        "control_set": as_list(space.get("control_sets"), [[]]),
        "iv_candidate": as_list(space.get("iv_candidates"), [None]),
        "mechanism": as_list(space.get("mechanisms"), [None]),
        "estimator": as_list(space.get("estimators"), ["primary"]),
        "sample": as_list(space.get("samples"), ["baseline"]),
    }
    count = 1
    for values in dimensions.values():
        count *= len(values)
    if count > args.max_specs:
        raise SystemExit(f"specification grid has {count} rows; max is {args.max_specs}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as handle:
        for combination in itertools.product(*dimensions.values()):
            spec = {
                "adapter_id": config["adapter_id"],
                "mode": "exploration",
                "estimand": config["causal_design"].get("primary_estimand"),
                "specification": {
                    "controls": combination[0],
                    "iv": combination[1],
                    "mechanism": combination[2],
                    "estimator": combination[3],
                    "sample": combination[4],
                },
            }
            spec_id = hashlib.sha256(canonical(spec).encode("utf-8")).hexdigest()[:16]
            record = {"spec_id": spec_id, "status": "pending", **spec}
            handle.write(canonical(record) + "\n")

    print(json.dumps({"status": "ok", "specifications": count, "output": str(args.output)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
