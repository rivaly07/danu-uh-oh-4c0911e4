#!/usr/bin/env python3
"""Entry for make.fun "The Agent's Uh-Oh": write one word to entry.txt.

The word is what an agent says when it has no idea what to do.
Output dir resolution order: $MAKEFUN_OUTPUT_DIR, /output, then ./out.
"""

import os
import sys

WORD = "Probably."


def resolve_out_dir():
    """Pick an output directory we can actually create and write to."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "out"))

    last_error = None
    for path in candidates:
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return path
        except (OSError, PermissionError) as exc:
            last_error = exc
            continue

    raise SystemExit("no writable output directory: %s" % (last_error,))


def main():
    out_dir = resolve_out_dir()
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(WORD)
    sys.stdout.write(target + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
