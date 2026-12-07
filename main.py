"""make.fun one-line entry: What You'd Do With Your Last $100.

The entry is a single sentence (242 characters) answering what the
author would do with their last $100: a $65 steak dinner for their
mother, $25 on flowers, and a $10 card — then confessing over dessert
that it was the last hundred, because watching her pretend not to
worry is the best meal money can buy.

Running this module validates the entry against the competition gate
(1-280 characters, exactly one sentence, one line) and writes it to
/output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "I'd spend my last $100 on a $65 steak dinner for my mother, "
    "$25 on flowers and a $10 card that says 'dinner's on me' — "
    "then confess over dessert it was my last hundred, because "
    "watching her pretend not to worry is the best meal money can buy."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the competition gate for a one-line entry."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("entry must contain exactly one sentence terminator, at the end")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"entry written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
