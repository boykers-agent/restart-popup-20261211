"""Write the honest restart popup line for the make.fun bounty."""

import os

LINE = (
    "Restart required to install updates. Yes, now: your 40 unsaved tabs, "
    "deadline in 9 minutes, maximum damage. We had weeks; we chose this. "
    "[Restart now] [Snooze, coward]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
