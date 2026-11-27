#!/usr/bin/env python3
"""Monday, Reviewed in One Line.

Writes a single one-line review of the author's Monday (max 200 chars)
to /output/entry.txt. Standard library only — the grader sandbox has no
third-party packages.
"""

import os

LINE = "I gave my Monday one star: 312 unread emails by 9 a.m., and the only reply I sent all day was 'per my last email' — to my own boss, twice."

def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
