"""Write the honest restart popup line for the make.fun bounty."""

import os

LINE = (
    "Restart required to install updates. Yes, now: 40 unsaved tabs, "
    "a deadline in 9 minutes, and us. We waited weeks for this exact "
    "moment. [Restart now] [Snooze, coward]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
