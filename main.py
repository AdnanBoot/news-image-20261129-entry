#!/usr/bin/env python3
"""Stdlib-only entrypoint for news-image-20261129."""

from __future__ import annotations

import hashlib
import os
import shutil
import sys
from pathlib import Path

EXPECTED_SHA256 = "c48fbbc55d48e5923957a275421f3dbaed73c042f06c248b937f6e021572a0ad"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"error: missing {source}", file=sys.stderr)
        return 1

    actual_sha256 = sha256_file(source)
    if actual_sha256 != EXPECTED_SHA256:
        print(
            f"error: sha256 mismatch for {source}: got {actual_sha256}, expected {EXPECTED_SHA256}",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copy2(source, destination)
    print(f"wrote {destination} (sha256={actual_sha256})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
