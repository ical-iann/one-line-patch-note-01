"""Fix Human Sleep: Funniest Patch Note.

Competition: u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27
Harness: program/v1 (Python 3.13 on the grader; developed on 3.12).

The entry is one patch-note line announcing that human sleep is fixed.
This program writes that single line, unchanged, to ``entry.txt`` inside
the directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(the harness maps that directory to ``/output/entry.txt``).

The program is deterministic: no network, no randomness, no input
files, no timestamps. It writes exactly one line, UTF-8, with no
trailing newline, so repeated runs produce byte-identical output.
"""

import os

# The approved entry line. Do not edit: it is the submitted text.
LINE = "Fixed a bug where humans woke up tired. Sleep now works as intended; side effect: Mondays may feel optional."

# Competition gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 160
# characters, a single line, and not only whitespace. Note the bound is
# exclusive in the check below (len < MAX_CHARS), so 160 itself fails.
MAX_CHARS = 160


def validate_line(line: str) -> None:
    """Raise AssertionError if *line* would fail the competition gate."""
    assert 1 <= len(line) < MAX_CHARS, (
        f"line is {len(line)} chars, gate requires 1 to under {MAX_CHARS}"
    )
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip() == line, "line must not start or end with whitespace"
    assert line.strip(), "line must not be only whitespace"


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
