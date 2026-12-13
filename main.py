"""Write a wallet's one-line Yelp review of its owner's spending.

At most 199 characters, star-rating energy, with the specifics only
the wallet was there to witness.
Revised after a first run so the thin-wallet complaint closes it.
"""

import os

LINE = (
    "★☆☆☆☆ — Emptied me at 2:13 a.m. for $46 of phone-case "
    "'essentials', kept three gym subscriptions I never agreed to "
    "witness, and still asks why I feel thin."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
