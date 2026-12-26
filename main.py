"""Dressed for a verdict that never arrived.

Writes one deterministic line, at most 140 characters, to
/output/entry.txt: the thought that follows the typing dots
when they blink, hesitate, and disappear without a message.
"""

import os

PARTS = [
    "The dots stopped, so I wiped off the lipstick I'd put on to read a text",
    "I'd dressed my mouth like a juror for a verdict that never came.",
]

LINE = "—".join(PARTS)


def main():
    # One line only, inside the 140-character gate.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
