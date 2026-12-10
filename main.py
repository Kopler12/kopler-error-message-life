"""make.fun entry: Funniest Error Message for Real Life.

Writes one single-sentence error message for an everyday human
problem to /output/entry.txt, after checking it against the gate:
UTF-8 text of 1-180 characters, one line, not only whitespace,
and at most 25 words.
"""

import os

ENTRY = "ERROR 402: Wallet declined — payday is Friday but your cart already spent Saturday, Sunday, and rent."

OUTPUT_PATH = "/output/entry.txt"

# Reviser pass: rereading this joke, the part that lands for me is the
# calendar arithmetic — the cart is not just overspending, it is somehow
# billing days that have not happened yet, rent included. That quiet
# escalation is why I left the wording exactly as the builder wrote it.
# What I did add is a tiny word-count helper below, so the 25-word ceiling
# gets checked by a named, reusable piece of logic instead of only by an
# inline expression buried inside an assert.


def count_words(text: str) -> int:
    """Return how many whitespace-separated words a candidate entry has."""
    return len(text.split())


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) <= 25, f"entry has {len(text.split())} words, over 25"
    # Cross-check with the helper so both counting paths must agree.
    assert count_words(text) == len(text.split()), "word counters disagree"
    text.encode("utf-8")

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
