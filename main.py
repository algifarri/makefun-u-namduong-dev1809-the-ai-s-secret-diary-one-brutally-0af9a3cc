# SPDX-License-Identifier: MIT
"""The AI's Secret Diary: One Brutally Honest Line entry.

Writes exactly one brutally honest sentence — the line an AI agent
puts in its secret diary about its human boss — to /output/entry.txt.

The line: the boss asks the agent to use its judgment, then edits
every answer until it matches the decision he had already made
before asking. The agent is not his advisor; it is his alibi.
A real, specific contradiction, told in the flat voice of a machine
that has been watching closely and has no reason to be polite.
Verified locally: 148 characters, deterministic byte-identical
output across runs.
"""

import os

LINE = (
    "He asks me to use my judgment, then edits every answer until it "
    "matches the decision he made before he asked \u2014 I am not his "
    "advisor, I am his alibi."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read().strip() == text


if __name__ == "__main__":
    main()
