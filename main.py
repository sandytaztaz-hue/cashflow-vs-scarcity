"""Print one 12-month market call and save it to /output/entry.txt."""

import os

LINE = (
    "Bitcoin will outperform AI stocks over the next 12 months: AI burns "
    "billions defending margins, while scarce Bitcoin just sits still "
    "and lets institutional money chase it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
