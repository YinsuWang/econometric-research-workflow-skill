#!/usr/bin/env python3
"""Create a read-only inventory of a research repository."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


SKIP_DIRS = {".git", ".codex", ".codex_tmp", ".pytest_cache", "__pycache__"}


def sha256(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def category(relative: Path) -> str:
    first = relative.parts[0] if relative.parts else "root"
    mapping = {
        "data": "data",
        "scripts": "scripts",
        "results": "results",
        "outputs": "outputs",
        "docs": "docs",
        "memory": "memory",
        "skills": "skills",
        "research_config": "research_config",
    }
    return mapping.get(first, "other")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--hash", action="store_true", help="hash files no larger than --max-hash-mb")
    parser.add_argument("--max-hash-mb", type=float, default=20.0)
    args = parser.parse_args()

    root = args.root.resolve()
    files = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        record = {
            "path": relative.as_posix(),
            "category": category(relative),
            "bytes": path.stat().st_size,
            "modified": datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc).isoformat(),
        }
        if args.hash and record["bytes"] <= args.max_hash_mb * 1024 * 1024:
            record["sha256"] = sha256(path)
        files.append(record)

    payload = {
        "schema_version": "1.0",
        "read_only": True,
        "root": str(root),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "file_count": len(files),
        "files": sorted(files, key=lambda item: item["path"]),
    }
    rendered = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(json.dumps({"status": "ok", "file_count": len(files), "output": str(args.output)}, ensure_ascii=False))
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
