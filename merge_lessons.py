"""
Merge lesson files into one text file.

Usage:
    python merge_lessons.py                        # days 1-50 -> lessons-0001-0050.txt
    python merge_lessons.py --start 51 --end 100
    python merge_lessons.py --output all.txt
    
    python merge_lessons.py --start 1 --end 100; 
    python split_lessons.py --input lessons-0001-0100.txt --start 1 --end 100
    
    python merge_lessons.py --start 101 --end 200; 
    python split_lessons.py --input lessons-0101-0200.txt --start 101 --end 200
    
    python split_lessons.py --input lessons-0101-0200.txt --start 101 --end 200

    python merge_lessons.py --start 201 --end 300; 
    python split_lessons.py --input lessons-0201-0300.txt --start 201 --end 300

    python merge_lessons.py --start 301 --end 400; 
    python split_lessons.py --input lessons-0301-0400.txt --start 301 --end 400

    python merge_lessons.py --start 401 --end 500; 
    python split_lessons.py --input lessons-0401-0500.txt --start 401 --end 500 

    python merge_lessons.py --start 501 --end 600; 
    python split_lessons.py --input lessons-0501-0600.txt --start 501 --end 600

    python merge_lessons.py --start 601 --end 700; 
    python split_lessons.py --input lessons-0601-0700.txt --start 601 --end 700

    python merge_lessons.py --start 701 --end 800; 
    python split_lessons.py --input lessons-0701-0800.txt --start 701 --end 800

    python merge_lessons.py --start 801 --end 900; 
    python split_lessons.py --input lessons-0801-0900.txt --start 801 --end 900

    python merge_lessons.py --start 901 --end 1000; 
    python split_lessons.py --input lessons-0901-1000.txt --start 901 --end 1000

    python merge_lessons.py --start 1001 --end 1100; 
    python split_lessons.py --input lessons-1001-1100.txt --start 1001 --end 1100


"""

import argparse
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LESSONS_DIR = BASE_DIR / "lessons"
SEPARATOR = "\n\n" + "=" * 80 + "\n\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=50)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    output = args.output or BASE_DIR / f"lessons-{args.start:04d}-{args.end:04d}.txt"

    parts = []
    missing = []
    for day in range(args.start, args.end + 1):
        file = LESSONS_DIR / f"day-{day:04d}.md"
        if file.exists():
            parts.append(file.read_text(encoding="utf-8").strip())
        else:
            missing.append(day)

    output.write_text(SEPARATOR.join(parts) + "\n", encoding="utf-8")
    print(f"Merged {len(parts)} file(s) into {output}")
    if missing:
        print(f"Missing days: {missing}")


if __name__ == "__main__":
    main()
