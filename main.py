#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable). Stdlib only.
"""
import os
import sys

STEPS = [
    "1. Off the heat now; don't stir, or burnt bits will spread through the good rice.",
    "2. Spoon only the pale top into a clean bowl, leaving every charred bit in the pot.",
    "3. Rest 5 minutes under a damp cloth to lift the burnt smell, then fluff — no water, no mush.",
]

ENTRY = "\n".join(STEPS)


def check(entry=ENTRY):
    """Validate the bounty constraints: exactly three steps, <=280 chars."""
    lines = entry.split("\n")
    assert len(lines) == 3, f"expected exactly 3 lines, got {len(lines)}"
    for i, line in enumerate(lines, 1):
        assert line.strip(), f"step {i} is empty"
        assert line.startswith(f"{i}."), f"step {i} must start with '{i}.'"
    assert len(entry) <= 280, f"entry is {len(entry)} chars, limit is 280"
    # Each step must be short and cover its job: stop the scorch spreading,
    # keep charred bits out, and lift the smell without adding water.
    for i, line in enumerate(lines, 1):
        assert len(line) <= 100, f"step {i} is {len(line)} chars, keep it short"
    lowered = entry.lower()
    for needle in ("don't stir", "charred", "damp cloth", "no water"):
        assert needle in lowered, f"entry must mention {needle!r}"
    return True


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    check()
    if "--check" in argv:
        print(f"OK: 3 steps, {len(ENTRY)} chars (limit 280)")
        print(ENTRY)
        return 0
    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars, 3 steps")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
