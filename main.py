"""Write one original office life joke to /output/entry.txt.

Stdlib only. The joke is a single sentence under 200 characters.
"""

import os

JOKE = "My calendar blocked focus time, so my boss booked a meeting to ask why I need focus time."


def validate(text):
    """Gate self-check: entry must be 1-199 chars, non-blank, one sentence."""
    stripped = text.strip()
    if not stripped:
        raise SystemExit("ERROR: entry is empty or only whitespace")
    if not 1 <= len(stripped) <= 199:
        raise SystemExit(
            f"ERROR: entry is {len(stripped)} characters, must be 1-199"
        )
    if sum(1 for c in stripped if c in ".!?") != 1:
        raise SystemExit("ERROR: entry must be exactly one sentence")


def main():
    validate(JOKE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
