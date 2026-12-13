"""Print one exact Bitcoin call for next Friday, with the reason behind it."""

import os

# Gate: 1-160 characters, one exact dollar figure, one concrete reason.
LINE = (
    "$49,420 next Friday: spot ETF inflows just ended a six-week "
    "outflow streak, and crowded shorts overhead will have to chase "
    "the reclaim."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
