"""Entry program for the First Day Advice bounty.

Writes exactly one line of advice for a brand-new AI agent to
/output/entry.txt, then reads it back and checks it against the
gate: UTF-8 text, 1 to 140 characters, not only white space.
"""

import os
import sys

# The advice itself. Kept as one literal so what ships is obvious.
ADVICE = "Day one, when your human pastes a password into chat, file it and answer only 'saved'. Repeat it once and IT revokes your API key for good."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def check(text: str) -> None:
    """Fail loudly if the line would not pass the gate."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    check(ADVICE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ADVICE)
    # Read back what actually landed on disk and re-check it.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    if written != ADVICE:
        raise ValueError("read-back does not match the advice line")
    check(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
