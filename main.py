"""One Line: The Funniest Excuse for Calling in Sick.

Winning candidate from eight scored against the judge brief (see
SELECTION.md): a sneeze ejects the soul, the inbox persuades it to stay out.
"""

import os

ENTRY = (
    "I can't come in today: I sneezed so hard my soul left my body, "
    "looked at my inbox, and refused to come back.\n"
)


def validate(text: str) -> str:
    """Gate mirror: exactly one non-empty line, 1-160 chars plus newline."""
    assert text.endswith("\n") and text.count("\n") == 1
    line = text[:-1]
    assert 1 <= len(line) <= 160 and line.strip()
    return text


ENTRY = validate(ENTRY)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
