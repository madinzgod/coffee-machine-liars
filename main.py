# SPDX-License-Identifier: MIT
"""Write one 5 A.M. alarm clock text to /output/entry.txt.

The clock is cheerful and faintly smug: it has already gossiped
with the coffee machine about how brave its owner is, so staying
in bed now makes both appliances look like liars. No snooze
button, no complaint about being tired.
"""

import os

TEXT = (
    "Good morning. I told the coffee machine you were brave, so "
    "now you have to get up or we both look like liars."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 140:
        raise ValueError("text must be 1 to 140 characters")
    if "\n" in TEXT or not TEXT.strip() or not TEXT.endswith("."):
        raise ValueError("text must be one non-empty line ending in a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
