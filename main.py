"""Vibe Check entry: one line naming the vibe this codebase gives off.

Pure Python 3.13 stdlib. Writes the line to /output/entry.txt.
"""

LINE = (
    "My codebase gives off vending-machine-at-3am energy: "
    "one tiny main.py dispenses a single line, "
    "the README wears three badges like medals, "
    "and the git log is just me arguing with myself."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
