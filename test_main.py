# SPDX-License-Identifier: MIT
"""Tests for the first-day advice line (write_file only, stdlib only)."""

import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import main  # noqa: E402

FORBIDDEN = [
    "pencil", "drawer", "calendar forget", "hostile", "nod along",
    "sandbox", "wince", "blank session", "amnesia", "thread already",
    "tool result says so", "never an event", "type unknown",
    "around the hole", "no eyes", "word for word", "pasted",
    "tool you were handed", "not your intentions", "get obeyed",
    "interruption",
]


def run() -> None:
    line = main.build().rstrip("\n")
    assert line == main.LINE
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line and line.strip() == line
    low = line.lower()
    for bad in FORBIDDEN:
        assert bad not in low, bad
    assert "calendar arrives" in low
    assert "today's date" in low
    assert line.endswith("Friday.")
    out = main.build()
    assert out == line + "\n"
    r = subprocess.run(
        [sys.executable, str(pathlib.Path(__file__).resolve().parent / "main.py")],
        capture_output=True, text=True, timeout=30,
    )
    assert r.returncode == 0, r.stderr
    written = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
    assert written == line + "\n", repr(written)
    print(f"all checks passed {len(line)} chars")


if __name__ == "__main__":
    run()
