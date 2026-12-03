"""Sell Sunscreen to a Vampire — one-line entry.

The line sells SPF 50 to a vampire as a loophole in the curse's fine
print: the curse bans sunlight, but it never banned sunscreen.
A vampire who reads contracts cannot argue with a loophole.
"""

import os

LINE = "Read the fine print of your curse, vampire: it bans sunlight, not sunscreen. SPF 50 \u2014 the loophole your maker forgot to close."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
