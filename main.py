"""One-line passive-aggressive note for a coffee machine left with two drops.

Revised after a local run: keeping one drop as evidence beat the
rumor-with-caffeine draft because the visual gag is sharper.
"""

import os

LINE = "Thanks for leaving two drops — I drank one and kept the other as evidence."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
