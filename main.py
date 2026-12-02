"""The Dinner Table Argument Line - make.fun entry.

Writes one single-sentence unpopular food opinion to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

TEXT = "'For the table to share' is collective punishment for the one person who knew what they wanted."


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only white space,
    # a single sentence on a single line of at most 25 words.
    assert 1 <= len(TEXT) <= 180, "gate: entry must be 1-180 characters"
    assert TEXT.strip() and "\n" not in TEXT, "gate: single non-blank line"
    assert len(TEXT.split()) <= 25, "gate: entry must be at most 25 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
