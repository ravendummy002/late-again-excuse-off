"""Late Again: The One-Line Excuse-Off.

Writes the single funniest excuse for arriving late to /output/entry.txt.
One sentence, under 140 characters, funny on first read and still something
a real person could plausibly say walking in late.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 the cat sat on my car keys, and by the time "
    "we negotiated, I'd lost the argument and the parking spot."
)

assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
assert EXCUSE.count(".") == 1, "excuse must be a single sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
