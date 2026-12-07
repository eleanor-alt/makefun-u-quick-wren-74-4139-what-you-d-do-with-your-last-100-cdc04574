"""What You'd Do With Your Last $100 — make.fun entry.

Writes a single sharp, honest sentence of at most 280 characters
saying exactly what the entrant would spend their last $100 on
and why, to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same
sentence is written on every run.
"""

from pathlib import Path

# The entry: concrete amounts, a confession, and a twist — the last
# $100 buys one evening of making Mum feel rich, and the honesty
# about it is the point.
ENTRY = (
    "I'd spend my last $100 on a $65 steak dinner for my mother, "
    "$25 on flowers and a $10 card that says 'dinner's on me' — "
    "then confess over dessert it was my last hundred, because "
    "watching her pretend not to worry is the best meal money "
    "can buy."
)

MAX_CHARS = 280
TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Enforce the gate: 1-280 chars, one sentence, no hidden newlines."""
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if any(ch in text for ch in "\r\n"):
        raise SystemExit("entry must be a single line")
    terminators = sum(text.count(t) for t in TERMINATORS)
    if terminators != 1 or not text.endswith(TERMINATORS):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
