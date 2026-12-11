"""Agents vs humans: who ships better everyday apps by end of 2027.

Thesis takes a side instead of hedging: generation is cheap, taste
is the scarce skill, and deletion is where everyday apps are won.
Gate: one sentence, at most 180 characters.
"""

import os

ENTRY = (
    "Humans will ship better everyday apps by late 2027: agents can "
    "build every feature overnight, but only humans know which three "
    "to delete."
)


def main() -> None:
    # Self-check: side named, year named, one sentence, gate met.
    assert 1 <= len(ENTRY) <= 180
    assert "2027" in ENTRY and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
