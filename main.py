"""A Monday-morning excuse, in one line.

Monday is cast as a burglar roommate who broke in just after
midnight: the alarm ends up hidden under the pillow, the keys
are left hanging in the door, and the patience is taken last,
in that order, like items on a police report. The unpaid rent
is the physical evidence left at the scene, and it turns a
generic Monday complaint into a small theft story. No snooze
button, no five more minutes, no Monday syndrome.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "Monday broke in at 12:01, hid my alarm under the pillow, "
    "left my keys in the door, took my patience last—and still "
    "hasn't paid rent."
)


def main() -> None:
    # One line, at most 160 characters, per the bounty gate.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # stdout mirrors entry.txt exactly, one line only.
    print(ENTRY)


if __name__ == "__main__":
    main()
