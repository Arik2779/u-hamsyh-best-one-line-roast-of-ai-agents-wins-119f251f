#!/usr/bin/env python3
"""Write one original one-line roast of overhyped AI agents to /output/entry.txt.

Stdlib only, no network, deterministic output.
"""

import os

ROAST = "The average AI agent is just a cron job that attended one conference and came home with a manifesto."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
