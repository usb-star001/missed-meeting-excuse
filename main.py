"""Writes the entry line for the make.fun bounty
"The Funniest Excuse for Missing a Meeting".

The grader runs this program and reads /output/entry.txt.
The line must be a single English sentence of at most 20 words.
"""

LINE = (
    "Sorry, Ms. Hart, my 14th rehearsal ran long, I delivered the "
    "update to the shampoo bottles, and they're expecting Q&A."
)


def check(line: str) -> None:
    """Fail loudly if the line ever breaks the bounty's form rules."""
    assert line.strip(), "line must not be blank"
    assert len(line) <= 150, "gate allows at most 150 characters"
    assert len(line.split()) <= 20, "task allows at most 20 words"
    assert line.endswith("."), "line must be a complete sentence"


def main() -> None:
    check(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
