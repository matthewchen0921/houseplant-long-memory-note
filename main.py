"""The Houseplant's Long Memory entry.

Writes one line (at most 200 characters) to /output/entry.txt: the note a
neglected houseplant leaves for the person who forgot to water it — polite
on the surface, cutting underneath, and counting the days.
"""

import os

ENTRY = (
    "No hurry at all: I rationed my last water for nineteen days, "
    "watched my soil crack, dropped the new leaf I'd grown for you, "
    "and told the fern you were probably fine."
)


def main() -> None:
    # The courtesy is the knife: "no hurry" and "probably fine" do the
    # accusing, while the cracked soil and the dropped leaf keep the
    # guilt rooted in plant life rather than explanation.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
