"""Entry for make.fun: The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday

Writes one original line to /output/entry.txt.
Standard library only. Deterministic. Cleans only the output
directory's contents, never removes the directory itself.
"""

import os
import shutil
import sys

ENTRY = "I heard you tell the kettle I'm 'basically instant,' so the beans are brewing this in protest - one slow, steamy drip at a time, while you hover, mug in hand."
MAX_CHARS = 160


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print("entry fails the character gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
