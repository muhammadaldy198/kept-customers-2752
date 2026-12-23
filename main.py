"""Emit the funds-customers call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin funds lost $7.7B this year; "
    "AI funds kept customers."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Funds lost, customers kept.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
