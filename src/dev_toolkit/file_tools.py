import os
import re
import sys
from pathlib import Path
from typing import List, Optional


def rename_files(args):
    path = Path(args.path)
    pattern = args.pattern
    files = list(path.glob(pattern)) if not args.recursive else list(path.rglob(pattern))
    
    for f in files:
        if f.is_file():
            new_name = f.name
            if args.find:
                new_name = new_name.replace(args.find, args.replace or "")
            if new_name != f.name:
                new_path = f.parent / new_name
                if args.dry_run:
                    print(f"Would rename: {f} -> {new_path}")
                else:
                    f.rename(new_path)
                    print(f"Renamed: {f} -> {new_path}")


def find_files(args):
    path = Path(args.path)
    files = list(path.rglob(args.pattern)) if args.recursive else list(path.glob(args.pattern))
    for f in sorted(files):
        print(f)


def get_size(args):
    path = Path(args.path)
    if path.is_file():
        size = path.stat().st_size
        print(f"{format_size(size)}\t{path}")
    elif path.is_dir():
        total = 0
        for f in path.rglob("*"):
            if f.is_file():
                s = f.stat().st_size
                total += s
                print(f"{format_size(s)}\t{f}")
        print(f"\nTotal: {format_size(total)}")


def format_size(size: int) -> str:
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def show_tree(args):
    path = Path(args.path)
    for line in generate_tree(path):
        print(line)


def generate_tree(path: Path, prefix: str = "", is_last: bool = True) -> List[str]:
    lines = []
    if path.is_dir():
        connector = "└── " if is_last else "├── "
        lines.append(f"{prefix}{connector}{path.name}/")
        children = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name))
        extension = "    " if is_last else "│   "
        for i, child in enumerate(children):
            last = i == len(children) - 1
            lines.extend(generate_tree(child, prefix + extension, last))
    else:
        connector = "└── " if is_last else "├── "
        lines.append(f"{prefix}{connector}{path.name}")
    return lines


def clean_files(args):
    path = Path(args.path)
    patterns = ["__pycache__", ".pyc", ".DS_Store", "Thumbs.db", "*.tmp", "*.bak"]
    cleaned = 0
    for pattern in patterns:
        for f in path.rglob(pattern):
            if args.dry_run:
                print(f"Would remove: {f}")
            else:
                if f.is_dir():
                    import shutil
                    shutil.rmtree(f)
                else:
                    f.unlink()
                print(f"Removed: {f}")
                cleaned += 1
    if not args.dry_run:
        print(f"Cleaned {cleaned} items")


def handle_file(args):
    actions = {
        "rename": rename_files,
        "find": find_files,
        "size": get_size,
        "tree": show_tree,
        "clean": clean_files,
    }
    actions[args.action](args)
