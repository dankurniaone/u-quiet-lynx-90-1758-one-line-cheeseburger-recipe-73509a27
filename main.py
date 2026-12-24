import os

RECIPE = (
    "Toast soft bun 20s; sear thin 45g beef patty 90s, flip, "
    "American cheese 30s; crown: 2tsp ketchup, 1tsp mustard, "
    "diced onion, 2 pickles; wrap 60s till pillowy."
)


def write_entry():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(RECIPE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
