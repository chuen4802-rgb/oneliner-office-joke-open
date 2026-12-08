"""Office one-liner entry for The Office One-Liner Open.

Writes a single office joke to /output/entry.txt and reads it back to
check it against the competition gate (1-280 characters, not blank).
Standard library only; deterministic; no network, no subprocess.
"""

import os

JOKE = (
    # One line, one office scene: a stale whiteboard nobody dares erase.
    "The whiteboard still says Q3 goals from two years ago, "
    "and nobody erases it because erasing it would be a decision."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    if text != JOKE:
        raise SystemExit("entry.txt does not match the joke")
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry.txt length outside the 1-280 gate")
    if not text.strip():
        raise SystemExit("entry.txt is blank")


if __name__ == "__main__":
    main()
