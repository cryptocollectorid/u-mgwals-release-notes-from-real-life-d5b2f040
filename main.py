#!/usr/bin/env python3
"""Release Notes From Real Life — one changelog line about a daily habit.

Writes a single release-note-style line (max 160 characters) to
/output/entry.txt.
"""

import os

ENTRY = (
    "v1.0.3 — Fixed: the 3 a.m. wake-up no longer opens a full life "
    "review; it stares at the ceiling for 20 minutes, then files itself "
    "under 'tomorrow's problem'."
)

assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
