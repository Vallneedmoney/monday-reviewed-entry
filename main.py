#!/usr/bin/env python3
"""Monday, Reviewed in One Line.

Writes a single one-line review of the author's Monday (max 200 chars)
to /output/entry.txt. Standard library only — the grader sandbox has no
third-party packages.

The line is framed as a one-star review (the brief's first criterion: a
review of the entrant's own Monday, not a joke about something else) and
ends on a single peak — the passive-aggressive "per my last email" sent
to the speaker's own boss, twice — with the inbox count (312 unread by
9 a.m.) as the concrete detail.
"""

import os

MAX_CHARS = 200

LINE = "I gave my Monday one star: 312 unread emails by 9 a.m., and the only reply I sent all day was 'per my last email' — to my own boss, twice."

def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
