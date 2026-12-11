"""One Line: The Moon's Review of Earth — make.fun entry."""

import os

LINE = (
    "I pulled your tides for four billion years before you looked back; "
    "you left footprints, golf balls, then stopped calling."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 140


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    else:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        print(LINE)


if __name__ == "__main__":
    main()
