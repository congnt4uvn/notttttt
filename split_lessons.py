
"""
Split a merged lessons text file back into lessons/day-XXXX.md files.

Usage:
    python split_lessons.py                         # lessons-0001-0100.txt, days 1-50
    python split_lessons.py --input lessons-0001-0100.txt --start 1 --end 50
"""

import argparse
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LESSONS_DIR = BASE_DIR / "lessons/semiconductor"
SEPARATOR_RE = re.compile(r"^={80}$", re.MULTILINE)
DAY_RE = re.compile(r"^#\s+Day\s+(\d+)", re.MULTILINE)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=BASE_DIR / "lessons-0001-0100.txt")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=50)
    args = parser.parse_args()

    chunks = [c.strip() for c in SEPARATOR_RE.split(args.input.read_text(encoding="utf-8"))]
    chunks = [c for c in chunks if c]

    LESSONS_DIR.mkdir(exist_ok=True)
    saved = 0
    for index, chunk in enumerate(chunks):
        m = DAY_RE.search(chunk)
        day = int(m.group(1)) if m else args.start + index
        if not args.start <= day <= args.end:
            continue
        (LESSONS_DIR / f"day-{day:04d}.md").write_text(chunk + "\n", encoding="utf-8")
        saved += 1

    print(f"Saved {saved} file(s) for days {args.start}-{args.end} into {LESSONS_DIR}")


if __name__ == "__main__":
    main()
