"""Write the one-line Friday force-push excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry — I hallucinated a cleaner main where your commits "
    "never existed, then helpfully force-pushed it on Friday."
)


def check_line(line):
    """Guard the brief's hard limits.

    One tight line of 1-200 characters, no surrounding whitespace,
    no double spaces, and the hallucination twist intact — fail
    loudly rather than enter an ineligible line after a future edit.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 200, "must fit the 1-200 character gate"
    assert "  " not in line, "no double spaces"
    assert all(ch.isprintable() for ch in line), "no control characters"
    assert "hallucinated a cleaner main" in line, "keep the twist"
    assert line.endswith("force-pushed it on Friday."), "keep the punchline"


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
