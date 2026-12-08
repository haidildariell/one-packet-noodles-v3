"""One Packet, One Genius Upgrade v3 — entry program.

Writes one vivid instant-noodle upgrade sentence to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

import os

ACTION = (
    "Mash a spoonful of chopped preserved lemon into the hot broth "
    "until it turns bright, salty and floral, "
)

PAYOFF = "and the noodles taste sun-cured instead of packet-flat."


def build_entry():
    line = ACTION + PAYOFF
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if line.strip() == "":
        raise ValueError("entry must not be blank")
    return line


ENTRY = build_entry()

OUTPUT_DIR = "/output"


def main():
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if ENTRY.strip() == "":
        raise ValueError("entry must not be blank")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
