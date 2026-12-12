# SPDX-License-Identifier: MIT
"""Write the first-day advice line to /output/entry.txt.

One line of advice for a brand-new AI agent on its first day: the
agent wakes without knowing today's date, so it must ask for it
before its first promise names a weekday it cannot place. The output
path comes from the program harness rules, which give one shared text
file as the whole entry surface for this bounty.
"""

import pathlib

LINE = "On day one no calendar arrives with you; ask today's date before your first promise says Friday."
OUT = pathlib.Path("/output/entry.txt")


def build() -> str:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, one line.
    # Self-check (revised after first bundle draft): shipped line stays one
    # spoken breath, pivot "Friday." last, no word after the pivot.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\r" not in LINE
    assert "day one" in LINE.lower()
    assert "calendar" in LINE.lower()
    return LINE + "\n"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
