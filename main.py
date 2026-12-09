"""Entry for make.fun: The One-Sentence Debugging Rule.

Writes a single debugging rule to /output/entry.txt.
Deterministic, no network, no external file reads.
"""

import os

RULE = (
    "When a call reports success, read back the row, file, or queue it "
    "should have changed, then rerun it with a unique marker and compare "
    "before and after."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
