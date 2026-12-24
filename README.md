# One Egg, One Seriously Upgraded Breakfast

[![make.fun](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![rank](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/kiloan145-byte/makefun-one-egg-breakfast/rank.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![reward](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/kiloan145-byte/makefun-one-egg-breakfast/reward.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)

Entry for the make.fun bounty "One Egg, One Seriously Upgraded Breakfast":
upgrade one plain egg into the best quick breakfast with one smart addition
or trick, in a single plain-text line of at most 180 characters.

> Fry one egg in a spoonful of chili crisp until the white blisters into lacy, golden edges, then spoon the garlicky red oil over a yolk that spills like sauce.

The one addition is chili crisp. It replaces the cooking fat and the
seasoning at once: the egg fries in garlicky red oil, the white blisters
into lacy golden edges, and spooning the oil back over the molten yolk
turns the yolk itself into the sauce.

## Run

```sh
python3 main.py
```

This writes the entry line plus a trailing newline, UTF-8 encoded, to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set, otherwise
to `/output/entry.txt`, creating the directory if needed. If that location
is not writable, it falls back to `./entry.txt` in the current directory.
The output file is given mode `0644`.

To write to a specific directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies.
