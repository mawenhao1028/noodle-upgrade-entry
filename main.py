#!/usr/bin/env python3
"""
Entrypoint for make.fun bounty "One Instant Noodle Pack, One Genius Upgrade".

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "Sizzle the soup base in three tablespoons of smoking-hot peanut oil with "
    "slivered garlic and scallion whites until gold, then add water: a glossy, "
    "nutty, ten-hours-deep broth."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"Written to /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
