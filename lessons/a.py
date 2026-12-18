"""Split a txt file created by merge_files.py back into the original files.

Usage:
    python split_file.py
    python split_file.py -i a.txt -o split_output
"""
import argparse
import re
from pathlib import Path

MARKER_RE = re.compile(r"^<<<<< FILE: (.+?) >>>>>\r?\n", re.MULTILINE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-i", "--input", default="merged.txt", help="Merged txt file")
    parser.add_argument("-o", "--output-dir", default="split_output", help="Output folder")
    args = parser.parse_args()

    with open(args.input, encoding="utf-8", newline="") as f:
        data = f.read()

    matches = list(MARKER_RE.finditer(data))
    if not matches:
        raise SystemExit("No file markers found.")

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(data)
        # Strip any directory part to prevent path traversal.
        name = Path(m.group(1)).name
        with open(out_dir / name, "w", encoding="utf-8", newline="") as out:
            out.write(data[m.end():end])

    print(f"Split into {len(matches)} files in {out_dir}")


if __name__ == "__main__":
    main()