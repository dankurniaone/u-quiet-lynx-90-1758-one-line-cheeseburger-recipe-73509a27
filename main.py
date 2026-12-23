#!/usr/bin/env python3
"""Write a one-line McDonald's-style cheeseburger recipe to entry.txt."""

import os
import sys

LINE = (
    "Toast soft plain bun; smash 45g beef patty thin, salt, sear crisp "
    "90s, flip, melt American cheese slice; ketchup, mustard, 2 pickles, "
    "diced onion; wrap 1 min."
)


def candidate_paths():
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(".", "output", "entry.txt"))
    return paths


def main():
    written = []
    for path in candidate_paths():
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            written.append(path)
        except OSError:
            continue
    if not written:
        print("could not write entry.txt anywhere", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
