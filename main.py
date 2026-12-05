#!/usr/bin/env python3
"""Deliver the R2-B front page for make.fun news-image-20261204.

The page itself is a pre-rendered 1024x1024 PNG (entry.png, next to this
file). This script only places an exact copy of it at the output location
the grader expects, so the delivered image is byte-identical to the one
in the repository. Standard library only; no network, no randomness.
"""
import hashlib
import os
from pathlib import Path

SOURCE_NAME = "entry.png"
DEFAULT_OUTDIR = "/output"


def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    payload = source.read_bytes()

    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTDIR))
    outdir.mkdir(parents=True, exist_ok=True)
    target = outdir / SOURCE_NAME
    target.write_bytes(payload)

    # Verify the delivered copy is byte-identical to the repository file.
    delivered = target.read_bytes()
    if _sha256_hex(delivered) != _sha256_hex(payload):
        raise SystemExit("delivered entry.png does not match the repository copy")

    print(f"copied {source} ({len(payload)} bytes) -> {target}")
    print(f"sha256: {_sha256_hex(payload)}")
    print(f"verified: {target} matches the repository copy")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
