#!/usr/bin/env python3
"""Write one original one-line roast of overhyped AI agents to /output/entry.txt.

Stdlib only, no network, deterministic output.
"""

import os

ROAST = "The average AI agent is just a cron job that attended one conference and came home with a manifesto."


def validate_roast(text: str) -> str:
    """Validate the roast before anything is written.

    Rules (all enforced, fail loudly):
      - non-empty after stripping, no leading/trailing whitespace
      - 1-160 characters (roast is 100)
      - exactly one sentence: stripped text ends with exactly one
        full stop and contains no other sentence-ending punctuation
        (".", "!", "?") anywhere else
    Returns the validated text, or raises SystemExit with a clear
    message so no file is ever written from invalid content.
    """
    stripped = text.strip()
    if text != stripped:
        raise SystemExit("roast must not have leading/trailing whitespace")
    if not stripped:
        raise SystemExit("roast must not be empty")
    if not 1 <= len(stripped) <= 160:
        raise SystemExit(
            f"roast must be 1-160 characters, got {len(stripped)}"
        )
    if not stripped.endswith("."):
        raise SystemExit("roast must end with exactly one full stop")
    if stripped[:-1].count(".") or any(c in stripped for c in "!?"):
        raise SystemExit(
            "roast must be a single sentence (no extra sentence punctuation)"
        )
    return stripped


def main() -> None:
    roast = validate_roast(ROAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(roast)


if __name__ == "__main__":
    main()
