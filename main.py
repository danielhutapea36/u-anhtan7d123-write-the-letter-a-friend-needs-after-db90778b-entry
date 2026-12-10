#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake.

The letter names how the mistake feels, passes on one honest lesson
worth keeping -- say, in one plain sentence, why you are buying and
what would make you sell -- and leaves the friend steadier and more
willing to keep going. It writes the letter to /output/entry.txt.
"""

import os

LETTER = (
    "Hey. I know that sick feeling \u2014 staring at the red number, "
    "refreshing it like it'll change its mind, wondering how you got "
    "here. I've been there. Here's the one thing I wish someone had "
    "told me before my first loss: if you can't say, in one plain "
    "sentence, why you're buying \u2014 and what would make you sell "
    "\u2014 then you're not investing, you're hoping. That's how I "
    "lost my first money: I bought a story someone else told me. "
    "Write the sentence down next time, before the money moves. It "
    "won't make you rich, but it'll keep a bad day from becoming a "
    "bad year. You're still here, and now you know. Keep going."
)

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 700
# characters, not only whitespace.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    letter = LETTER.strip()
    if not (1 <= len(letter) <= 700):
        raise ValueError(f"letter is {len(letter)} characters, gate needs 1-700")
    if not letter.strip():
        raise ValueError("letter must not be only whitespace")
    if any(ord(ch) < 32 and ch not in "\n\t" for ch in letter):
        raise ValueError("letter must not contain control characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(letter + "\n")


if __name__ == "__main__":
    main()
