"""make.fun entry: Funniest Error Message for Real Life.

Writes one single-sentence error message for an everyday human
problem to /output/entry.txt, after checking it against the gate:
UTF-8 text of 1-180 characters, one line, not only whitespace,
and at most 25 words.
"""

import os

ENTRY = "ERROR 402: Wallet declined — payday is Friday but your cart already spent Saturday, Sunday, and rent."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) <= 25, f"entry has {len(text.split())} words, over 25"
    text.encode("utf-8")

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
