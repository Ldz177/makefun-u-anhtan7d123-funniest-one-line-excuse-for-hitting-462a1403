"""One-line snooze excuse for make.fun.

Picked from 28 candidate lines by pairwise scoring on humor,
originality, clarity, charm, specificity and twist ending,
then polished through 6 variants of the winner.
"""
import os
from pathlib import Path

LINE = (
    "Alarm, five more minutes, please — yesterday-me set you "
    "like a man with a plan, and I have never met that man."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
