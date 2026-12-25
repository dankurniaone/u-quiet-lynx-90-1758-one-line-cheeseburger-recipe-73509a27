"""One-line cheeseburger recipe.

Seasoning goes on at the flip, while the second side sears. Amounts for
ketchup and mustard stay off the line; a cook knows a squeeze, and the
characters do more work naming salt and pepper. The wrap at the end is
the steam step that melts everything into one soft bite.
"""

import os

ENTRY = (
    "Toast soft bun; sear thin 45g beef patty 90s, flip, salt and pepper, "
    "American cheese; crown: ketchup, mustard, diced onion, 2 pickles; "
    "wrap 60s till pillowy."
)


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(os.getcwd(), "output")


def main():
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            print(path)
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
