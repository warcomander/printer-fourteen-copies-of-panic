import os

# The printer's defence: fourteen panic copies, one sheet of paper.
ENTRY = (
    "You pressed Print 14 times. I have 14 copies of your panic, "
    "one sheet of paper, and now we're both jammed."
)


def main() -> None:
    """Write the one-line entry where the grader reads it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
