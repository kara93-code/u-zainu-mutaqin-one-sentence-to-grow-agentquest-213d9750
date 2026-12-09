#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one concrete growth idea for AgentQuest -- more badge mints
and more daily check-ins -- to /output/entry.txt.
"""

from __future__ import annotations

import os

SENTENCE = (
    "Let a 7-day check-in streak mint a 'Week Keeper' badge that "
    "unlocks a bonus check-in chest the next morning, so the streak "
    "itself becomes the reason to return tomorrow."
)

OUTPUT_PATH = "/output/entry.txt"


def _validate(sentence: str) -> None:
    """Enforce the contest gate before writing anything."""
    if not sentence.strip():
        raise ValueError("sentence is blank")
    if not 1 <= len(sentence) <= 240:
        raise ValueError("sentence must be 1-240 characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    _validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
