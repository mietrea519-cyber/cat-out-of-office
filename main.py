"""Cat's Out-of-Office entry: one deadpan auto-reply line."""

import os

LINE = (
    "My human is on vacation, so I am acting manager: your email "
    "has been received and sat on, and I will reply promptly if "
    "it sounds like a can opening."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
