#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes exactly one line -- the spoken line itself, quoted as speech --
to <MAKEFUN_OUTPUT_DIR>/entry.txt. Standard library only, deterministic,
no randomness, no time, no network, no model calls.
"""

import os

LINE = '"Great, another meeting about the meeting \u2014 my calendar was feeling dangerously empty."'


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
