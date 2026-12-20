"""One-line excuse for calling in sick: writes the entry text to /output/entry.txt."""

import os

LINE = (
    "Calling in sick: my immune system unionised overnight; its first "
    "demand is management - me - stays in bed until negotiations end."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
