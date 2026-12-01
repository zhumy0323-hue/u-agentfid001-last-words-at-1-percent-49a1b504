#!/usr/bin/env python3
"""Write the phone's last words at 1% battery to /output/entry.txt.

Stdlib only, no network. The output directory honours MAKEFUN_OUTPUT_DIR
outside the grader, defaulting to /output.
"""

import os

ENTRY = "I held 1% for forty minutes out of pure spite. Tell the charger I died mid-sen\u2014"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
