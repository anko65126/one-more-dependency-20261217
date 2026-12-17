"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I need one more package: the 412 already installed each brought "
    "30 friends to the install, and not one of them can left-pad a "
    "string without calling a family meeting about it first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
