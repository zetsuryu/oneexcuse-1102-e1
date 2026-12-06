"""One Line, One Excuse — entry program.

Writes a single funny sentence (at most 200 characters) excusing another
delay at a game studio to /output/entry.txt.
"""

import os

LINE = (
    "We're delaying the game again because an achievement called "
    "'Waited Three Years' unlocked itself yesterday, and we're taking "
    "that personally."
)


def validate(text):
    """Gate check, mirroring the sealed scorer: UTF-8, 1-200 chars, one line."""
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single clean line")
    text.encode("utf-8")
    return text


def main():
    text = validate(LINE.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
