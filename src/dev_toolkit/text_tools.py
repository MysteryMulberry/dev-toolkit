import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional


def read_text(filepath: Optional[str] = None) -> str:
    if filepath:
        return Path(filepath).read_text(encoding="utf-8")
    return sys.stdin.read()


def write_text(content: str, filepath: Optional[str] = None):
    if filepath:
        Path(filepath).write_text(content, encoding="utf-8")
    else:
        print(content, end="")


def count_text(args):
    text = read_text(args.file)
    chars = len(text)
    chars_no_space = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))
    words = len(text.split())
    lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    non_empty_lines = sum(1 for line in text.splitlines() if line.strip())
    
    print(f"Characters: {chars}")
    print(f"Characters (no spaces): {chars_no_space}")
    print(f"Words: {words}")
    print(f"Lines: {lines}")
    print(f"Non-empty lines: {non_empty_lines}")
    
    word_freq = Counter(text.lower().split())
    print(f"\nTop 10 words:")
    for word, freq in word_freq.most_common(10):
        print(f"  {word}: {freq}")


def replace_text(args):
    text = read_text(args.file)
    if not args.find:
        print("Error: --find is required for replace", file=sys.stderr)
        sys.exit(1)
    result = text.replace(args.find, args.replace or "")
    write_text(result, args.output)


def trim_text(args):
    text = read_text(args.file)
    lines = [line.rstrip() for line in text.splitlines()]
    result = "\n".join(lines) + "\n"
    write_text(result, args.output)


def change_case(args):
    text = read_text(args.file)
    case_map = {
        "upper": str.upper,
        "lower": str.lower,
        "title": str.title,
        "capitalize": str.capitalize,
        "swap": str.swapcase,
    }
    result = case_map[args.case_type](text)
    write_text(result, args.output)


def unique_lines(args):
    text = read_text(args.file)
    seen = set()
    result = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped not in seen:
            seen.add(stripped)
            result.append(line)
    write_text("\n".join(result) + "\n", args.output)


def sort_lines(args):
    text = read_text(args.file)
    lines = text.splitlines()
    sorted_lines = sorted(lines, key=lambda x: x.strip().lower())
    write_text("\n".join(sorted_lines) + "\n", args.output)


def handle_text(args):
    actions = {
        "count": count_text,
        "replace": replace_text,
        "trim": trim_text,
        "case": change_case,
        "unique": unique_lines,
        "sort": sort_lines,
    }
    actions[args.action](args)
