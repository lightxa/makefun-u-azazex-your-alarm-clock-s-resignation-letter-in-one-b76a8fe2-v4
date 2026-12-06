"""Alarm clock resignation letter, variant 4.

One line, at most 199 characters: the clock resigns because the
snooze button has constructively dismissed it, silencing it nine
minutes at a time. The rooster takes over the morning shift.
Pure stdlib, deterministic, no network.
"""

ENTRY = (
    "I resign, effective Friday: the snooze button has "
    "constructively dismissed me, silencing me nine minutes "
    "at a time. The rooster takes over; it cannot be snoozed. "
    "Yours faithfully, the clock."
)


def main() -> None:
    import os

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
