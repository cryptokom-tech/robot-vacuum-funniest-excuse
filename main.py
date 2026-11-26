import os
import sys

LINE = "My cliff sensor thinks your black rug is the abyss, so I bravely refused to fall in."


def main() -> int:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    if not LINE.strip():
        return 1
    if len(LINE) < 1 or len(LINE) > 120:
        return 1
    if "\n" in LINE or "\r" in LINE:
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
