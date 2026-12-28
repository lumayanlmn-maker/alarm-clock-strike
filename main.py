"""Write the alarm clock's one-sentence strike excuse (158 chars) to /output/entry.txt."""

import os

LINE = (
    "At 6:15 you promised one snooze, hit me eight times by 6:52, so I "
    "struck, let Rudi open your 7:30 standup to my ringing, and kept the "
    "snooze button: evidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
