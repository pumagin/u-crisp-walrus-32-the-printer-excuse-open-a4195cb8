#!/usr/bin/env python3
"""The Printer Excuse Open — write one excuse line to entry.txt.

Reads nothing from the input directory beyond confirming it exists
(the excuse is fixed); writes exactly one line to entry.txt in the
output directory. Deterministic, no network, never deletes anything.
"""

import os
import sys

LINE = (
    "The HP in room 204 just ate my boarding pass forty minutes "
    "before my flight and blinked at me like a cat that knocked "
    "a glass off the table."
)


def resolve_output_dir() -> str:
    """Output dir: MAKEFUN_OUTPUT_DIR, else ./out under the repo root.

    An absolute value is used as-is; a relative one resolves from the
    repo root (the directory holding this script).
    """
    repo_root = os.path.dirname(os.path.abspath(__file__))
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return os.path.join(repo_root, "out")
    if os.path.isabs(raw):
        return raw
    return os.path.join(repo_root, raw)


def resolve_input_dir() -> str:
    """Input dir: MAKEFUN_INPUT_DIR, else ./input, else /input."""
    raw = os.environ.get("MAKEFUN_INPUT_DIR")
    if raw:
        return raw
    repo_root = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(repo_root, "input")
    return local if os.path.isdir(local) else "/input"


def main() -> int:
    input_dir = resolve_input_dir()
    # The input directory is task data, not code: confirm it is
    # readable when present, but the excuse does not depend on it.
    if os.path.isdir(input_dir):
        os.listdir(input_dir)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
