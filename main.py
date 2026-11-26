#!/usr/bin/env python3
"""The Excuse That Almost Works — one line a gamer texts the boss to skip
work during GTA 6 launch week (at most 20 words).

The excuse is 95% perfect: a real family emergency, a hurried text, a
flight tonight. It only fails on the last two words — the destination is
Vice City, which exists only in a video game. The tired manager almost
believes it, right up until the punchline.
"""

import os

ENTRY = (
    "Grandma's in the hospital, flying out tonight — "
    "the only flight left goes to Vice City."
)

WORDS = ENTRY.split()


def main() -> None:
    # The brief caps the excuse at 20 words; prove it on every run.
    assert len(WORDS) <= 20, f"excuse is {len(WORDS)} words, cap is 20"
    print(ENTRY)
    print(f"({len(WORDS)} words, cap 20)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
