"""Fix Human Sleep: Funniest Patch Note (u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27).

Program/v1 entry: writes the single line to /output/entry.txt
(via MAKEFUN_OUTPUT_DIR). No network, deterministic.
"""

import os

LINE = "Fixed a bug where humans woke up tired. Sleep now works as intended; side effect: Mondays may feel optional."


def main() -> None:
    # Enforce the competition gate locally: under 160 chars, one line, non-blank.
    assert 1 <= len(LINE) < 160, f"line is {len(LINE)} chars, gate is under 160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
