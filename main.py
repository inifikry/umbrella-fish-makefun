#!/usr/bin/env python3
"""One-line sales pitch entry for the make.fun bounty
"Sell a Comb to a Bald Man in One Line".

The pitch sells an umbrella to a fish: the thing is named, a price
is given, and the reason lands in the last few words, played dead
straight. The product/person pair is deliberately not the comb and
the bald man retold, so the absurdity is fresh rather than borrowed.

The line is a constant embedded in this file. The program reads no
input, uses no network, and writes exactly one sentence to
/output/entry.txt, so the output is identical on every run.
"""

LINE = "An umbrella, $15 \u2014 because a fish can swim anywhere, but it has never once stayed dry."


def main() -> None:
    """Write the single sales line to /output/entry.txt."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

