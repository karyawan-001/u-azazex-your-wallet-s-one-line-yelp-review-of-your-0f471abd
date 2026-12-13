"""One-line Yelp review from a worn-out wallet about its owner's spending."""

import os

LINE = (
    "★★☆☆☆ Six cards, zero savings: tips like a landlord, subscribes "
    "like a museum, and my last $20 gets spent like a group project — "
    "I'm not a wallet, I'm a crime scene still holding March receipts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
