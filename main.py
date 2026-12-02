#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth.

Writes a single original one-line 1-star review of Planet Earth to
/output/entry.txt, as the competition requires: UTF-8 text, one line,
1 to 159 characters.
"""

import os

REVIEW = (
    "One star. Gorgeous sunsets, but the landlord evicted the dinosaurs "
    "with a rock and still hasn't fixed the plumbing."
)


def main() -> None:
    # Gate check, mirroring the kit: one line, 1 to 159 characters.
    assert "\n" not in REVIEW and 1 <= len(REVIEW) <= 159
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
