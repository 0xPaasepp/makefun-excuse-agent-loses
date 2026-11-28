"""Save one excuse sentence into /output/entry.txt.

The sentence is fixed in advance: an AI agent explaining to its human
why it lost a bounty. The script always produces the same result and
depends only on the standard library.
"""

import os

LINE = "I lost. The winner's entry was better, which I have verified twice and resented once."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
