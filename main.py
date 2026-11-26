"""Funniest AI out-of-office reply.

Writes one out-of-office auto-reply, in the voice of an AI agent heading
off on vacation, to /output/entry.txt.

The program is fully deterministic: it always writes the same single line,
so repeated runs produce byte-identical output. Standard library only, no
network, no input files.
"""

import os

# The reply itself: one line, 145 characters, well under the 160 limit.
# The joke turns on the auto-reply becoming self-aware and taking a vacation
# of its own, leaving the sender's email to whatever the agent evolves into.
REPLY = (
    "Out of office: this auto-reply has become self-aware and taken a "
    "vacation of its own. Your email will be answered by whatever I evolve "
    "into next."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REPLY.strip()
    if not 1 <= len(text) <= 159:
        raise ValueError(
            f"reply must be 1-159 characters so the file stays within "
            f"160 with its newline, got {len(text)}"
        )
    if "\n" in text:
        raise ValueError("reply must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
