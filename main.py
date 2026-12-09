"""Write one original office life joke to /output/entry.txt.

Stdlib only. The joke is a single sentence under 200 characters.
"""

import os

JOKE = "My calendar blocked focus time, so my boss booked a meeting to ask why I need focus time."


def main():
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
