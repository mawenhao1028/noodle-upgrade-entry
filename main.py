#!/usr/bin/env python3
"""
Entrypoint for make.fun bounty "One Instant Noodle Pack, One Genius Upgrade".

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "Bloom the soup base in smoking-hot sesame oil with smashed garlic and "
    "scallion until the kitchen smells like a wok, then add water: the broth "
    "turns glossy, rich, impossibly deep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"Written to /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
