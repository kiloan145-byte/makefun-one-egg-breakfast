#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty.

One Egg, One Seriously Upgraded Breakfast: one plain egg upgraded with
one smart addition -- a spoonful of chili crisp. The egg fries in the
garlicky red oil until its white blisters into lacy, golden edges, and
the oil is spooned back over a yolk that spills like sauce. One jar,
one pan, under two minutes: heat, crunch, garlic, and a molten yolk.
"""

import os
import stat
import sys

ENTRY = (
    "Fry one egg in a spoonful of chili crisp until the white blisters "
    "into lacy, golden edges, then spoon the garlicky red oil over a "
    "yolk that spills like sauce."
)


def output_path():
    """Return the entry.txt path, preferring $MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def validate(entry):
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "http://" in entry or "https://" in entry or "#" in entry:
        raise ValueError("entry must not contain URLs or hashtags")
    entry.encode("utf-8")  # must be UTF-8 encodable


def write_entry(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    validate(ENTRY)
    try:
        path = write_entry(output_path())
    except OSError:
        path = write_entry(os.path.join(os.getcwd(), "entry.txt"))
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
