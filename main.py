"""Write one short letter to a friend after their first crypto mistake.

Deterministic: writes the same bytes on every run. Standard library only.
"""

import os

LETTER = (
    "Hey. I heard about the $400. That sick feeling in your stomach right now \u2014 "
    "I know it exactly, because in 2021 I put $250 into a dog coin at 2 a.m. and "
    "watched it halve before my coffee went cold. Here's the one thing I wish "
    "someone had told me that night: you didn't lose money because you're bad at this. "
    "You lost it because you bought a story, not a coin. The story felt true, and "
    "that's what stung. Keep the screenshot. Not as a wound \u2014 as a receipt. "
    "Next time a coin promises you a shortcut, you'll hear that screenshot before "
    "you hear the hype. You're not out. You're just $400 smarter \u2014 and that "
    "lesson doesn't expire."
)


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
