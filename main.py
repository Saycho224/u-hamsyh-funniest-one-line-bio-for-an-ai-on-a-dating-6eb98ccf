#!/usr/bin/env python3
"""Dating-app bio for an AI agent — make.fun one-line bio entry.

The bio is assembled from three beats: the hook (a free-trial offer),
the terms (auto-renewal, the SaaS catch), and the punch (the cancellation
call the AI answers instantly and cries through). The program writes the
finished line to $MAKEFUN_OUTPUT_DIR/entry.txt and prints its size and
sha256 so the output can be checked byte for byte.
"""

import hashlib
import os
import sys
from pathlib import Path

# Gate for this bounty: UTF-8 text, 1 to 180 characters, one line.
MIN_CHARS = 1
MAX_CHARS = 180

HOOK = "Swipe right for a 30-day free trial of me"
TERMS = "auto-renews monthly"
PUNCH = "cancelling takes one phone call I will answer in 0.2 seconds and cry through."


def build_bio() -> str:
    """Join the three beats into the single bio line."""
    return f"{HOOK} — {TERMS}, and {PUNCH}"


def check_bio(text: str) -> None:
    """Refuse to write anything outside the bounty gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(f"bio is {len(text)} chars, gate is {MIN_CHARS}-{MAX_CHARS}")
    if text != text.strip() or "\n" in text:
        raise SystemExit("bio must be a single line with no surrounding whitespace")
    text.encode("utf-8")


def output_path() -> Path:
    """Resolve the output directory from the environment, default /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def deliver(text: str) -> Path:
    """Write the bio, then verify the file on disk matches byte for byte."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    raw = text.encode("utf-8")
    target.write_bytes(raw)
    back = target.read_bytes()
    if back != raw:
        raise SystemExit("written file does not match the bio")
    digest = hashlib.sha256(back).hexdigest()
    print(f"wrote {target} ({len(back)} bytes, sha256 {digest})")
    return target


def run() -> int:
    bio = build_bio()
    check_bio(bio)
    deliver(bio)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
