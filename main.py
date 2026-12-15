"""One funny line about deploying code on a Friday.

The joke leans on the double meaning of "commit": shipping code on a
Friday is a commitment, and the weekend that follows is spent dreading
the on-call phone call from production. That specific dread -- not a
generic "debug all weekend" -- is what anyone who has pushed before a
weekend recognises instantly.
"""

import os

# Final line, tightened so the punch word ("call") lands last.
LINE = (
    "I deploy on Fridays like I date — commit fast, then spend "
    "the weekend dreading production's call."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, cap is 140"
    assert "\n" not in text, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
