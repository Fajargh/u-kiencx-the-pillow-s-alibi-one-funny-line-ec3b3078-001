"""Detained For Questioning.

The pillow's alibi, in its own voice: not lateness, a lawful
detention, with years of drool entered into evidence.
"""

import os

ENTRY = (
    "I didn't make you late; I detained you for questioning about why "
    "the alarm gets weekends and I get drooled on nightly."
)


def validate(text: str) -> None:
    """Hold the alibi to the brief: one line, at most 160 characters."""
    assert 1 <= len(text) <= 160, "character count over the cap"
    assert "\n" not in text, "one line, however guilty the pillow sounds"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
