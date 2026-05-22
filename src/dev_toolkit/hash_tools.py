import hashlib
import sys
from pathlib import Path
from typing import Optional


def compute_hash(algorithm: str, data: bytes) -> str:
    h = hashlib.new(algorithm)
    h.update(data)
    return h.hexdigest()


def hash_file(args):
    algorithm = args.action
    if args.text:
        data = args.text.encode("utf-8")
        result = compute_hash(algorithm, data)
        print(f"{algorithm}: {result}")
    elif args.file:
        content = Path(args.file).read_bytes()
        result = compute_hash(algorithm, content)
        print(f"{algorithm}({args.file}): {result}")
    else:
        data = sys.stdin.buffer.read()
        result = compute_hash(algorithm, data)
        print(f"{algorithm}: {result}")


def check_hash(args):
    if not args.file:
        print("File path required for hash check", file=sys.stderr)
        sys.exit(1)
    expected = input("Enter expected hash: ").strip()
    algorithm = args.action
    content = Path(args.file).read_bytes()
    actual = compute_hash(algorithm, content)
    if actual == expected:
        print(f"Match: {algorithm} hash verified")
    else:
        print(f"Mismatch: expected {expected}, got {actual}", file=sys.stderr)
        sys.exit(1)


def handle_hash(args):
    if args.action == "check":
        check_hash(args)
    else:
        hash_file(args)
