"""

Merge text/code files into one file, or split a merged file back into files.

Usage:
py merge_split.py merge --src . --out merge.txt
python merge_split.py split --src merge.txt --out merged_out

"""
import argparse
import sys
from pathlib import Path

BEGIN = "===== BEGIN FILE: "
END = "===== END FILE ====="
SUFFIX = " ====="

TEXT_EXTS = {
    ".py", ".js", ".ts", ".html", ".css", ".json", ".md", ".txt", ".bat",
    ".sh", ".yml", ".yaml", ".toml", ".ini", ".cfg", ".xml", ".sql", ".env",
}
SKIP_DIRS = {".venv", "venv", "__pycache__", ".git", ".pytest_cache", "node_modules", ".idea", ".vscode", "merged_out"}


def collect(src: Path, skip: set[Path]):
    for path in sorted(src.rglob("*")):
        if not path.is_file() or path.resolve() in skip:
            continue
        rel = path.relative_to(src)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.suffix.lower() not in TEXT_EXTS:
            continue
        yield rel, path


def merge(src: Path, out: Path) -> int:
    src = src.resolve()
    skip = {out.resolve(), Path(__file__).resolve()}
    count = 0
    with out.open("w", encoding="utf-8", newline="\n") as fh:
        for rel, path in collect(src, skip):
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                print(f"skip (not utf-8): {rel}")
                continue
            text = text.replace("\r\n", "\n")
            fh.write(f"{BEGIN}{rel.as_posix()}{SUFFIX}\n")
            fh.write(text if text.endswith("\n") or not text else text + "\n")
            fh.write(f"{END}\n")
            count += 1
    return count


def split(src: Path, out: Path) -> int:
    out = out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    name = None
    lines: list[str] = []
    for line in src.read_text(encoding="utf-8").splitlines(keepends=True):
        if name is None:
            if line.startswith(BEGIN) and line.rstrip("\n").endswith(SUFFIX):
                name = line[len(BEGIN):].rstrip("\n")[: -len(SUFFIX)]
                lines = []
        elif line.rstrip("\n") == END:
            target = (out / name).resolve()
            if out not in target.parents:
                raise ValueError(f"unsafe path in merge file: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("".join(lines), encoding="utf-8", newline="\n")
            count += 1
            name = None
        else:
            lines.append(line)
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge")
    m.add_argument("--src", default=".", type=Path)
    m.add_argument("--out", default="merge.txt", type=Path)
    s = sub.add_parser("split")
    s.add_argument("--src", default="merge.txt", type=Path)
    s.add_argument("--out", default="merged_out", type=Path)
    args = parser.parse_args()

    if args.cmd == "merge":
        print(f"merged {merge(args.src, args.out)} files -> {args.out}")
    else:
        print(f"split {split(args.src, args.out)} files -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
