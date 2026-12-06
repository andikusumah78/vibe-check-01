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

    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space — validate before writing, then read back.
    assert 1 <= len(LINE) <= 199, "line outside the 1-199 gate"
    assert LINE.strip(), "line is only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"


if __name__ == "__main__":
    main()
