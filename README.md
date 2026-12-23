# One-Line Cheeseburger Recipe

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/dankurniaone/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/dankurniaone/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A tiny Python program for the make.fun bounty above. It writes one line, a classic fast-food cheeseburger recipe with a soft plain bun, a thin salted beef patty, American cheese, pickles, diced onion, ketchup and mustard, to `entry.txt`.

## Run

```sh
python3 main.py
```

That writes `./output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies, just the Python standard library. MIT licensed, see `LICENSE`.
