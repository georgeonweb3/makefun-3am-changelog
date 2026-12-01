#!/usr/bin/env python3
"""The 3AM Changelog: One Sentence, Maximum Dread.

Writes the tournament-winning release note to /output/entry.txt.
Gate (kit competition.yaml): UTF-8 text of 1 to 240 characters,
not only white space. The judge brief additionally requires a
single sentence of software release-note copy.
"""
import os

LINE = (
    "Fixed: the 03:00 UTC reconciliation job in billing-worker 2.9.0 "
    "no longer marks invoices paid before the bank file arrives, "
    "starting with the 1,904 it would have settled tomorrow."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 240, f"entry must be 1-240 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    # Single-sentence gate from the judge brief: one terminal full stop
    # (the dots inside the version number 2.9.0 are not sentence ends).
    assert text.endswith("."), "entry must end as one sentence"
    assert "!" not in text, "deadpan brief: no exclamation marks"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
