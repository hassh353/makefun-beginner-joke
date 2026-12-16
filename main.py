#!/usr/bin/env python3
"""Entry for the make.fun bounty "One-Liner Laughs: A Beginner's Joke Bounty".

Gate: /output/entry.txt, UTF-8, 1-200 characters, exactly one sentence.

Candidates considered in this session:
- A fitness tracker applauding standing up (relatable, mild twist).
- A houseplant judging from the window (cute, slower payoff).
- A planner documenting avoidance (chosen: setup and twist in one
  breath, and almost everyone has bought the planner).
"""

import os

# Revision after the first run (118 chars): a semicolon and the
# contraction "I'm" make the twist arrive quicker and sound spoken.
ENTRY = (
    "I bought a planner to get my life together; now I own a "
    "beautifully organized record of everything I'm avoiding."
)


def main() -> None:
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    # One sentence: a single terminal period at the end.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "entry must be one sentence"
    assert encoded.decode("utf-8") == ENTRY

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")

    print(f"wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
