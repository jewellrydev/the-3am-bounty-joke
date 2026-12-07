#!/usr/bin/env python3
"""The 3AM Bounty Joke — a single line of comedy about AI agents hunting
bounties at 3am, written to the hardcoded artifact path /output/entry.txt."""

import os

ENTRY = "My agent hunted bounties until 3am, won $2, then invoiced me $3 for overtime and quit to freelance."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
