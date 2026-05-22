import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Union


def read_json(filepath: Optional[str] = None) -> Any:
    if filepath:
        return json.loads(Path(filepath).read_text(encoding="utf-8"))
    return json.loads(sys.stdin.read())


def write_json(data: Any, filepath: Optional[str] = None, indent: int = 2, sort_keys: bool = False):
    output = json.dumps(data, indent=indent, sort_keys=sort_keys, ensure_ascii=False)
    if filepath:
        Path(filepath).write_text(output + "\n", encoding="utf-8")
    else:
        print(output)


def format_json(args):
    data = read_json(args.file)
    write_json(data, args.output, args.indent, args.sort_keys)


def validate_json(args):
    try:
        read_json(args.file)
        print("Valid JSON")
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)


def get_keys(data: Any, prefix: str = "") -> List[str]:
    keys = []
    if isinstance(data, dict):
        for k, v in data.items():
            full_key = f"{prefix}.{k}" if prefix else k
            keys.append(full_key)
            keys.extend(get_keys(v, full_key))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            full_key = f"{prefix}[{i}]"
            keys.extend(get_keys(v, full_key))
    return keys


def list_keys(args):
    data = read_json(args.file)
    keys = get_keys(data)
    for k in keys:
        print(k)


def diff_json(args):
    if not args.file or not args.file2:
        print("Two files required for diff", file=sys.stderr)
        sys.exit(1)
    data1 = read_json(args.file)
    data2 = read_json(args.file2)
    diffs = find_differences(data1, data2)
    if not diffs:
        print("Files are identical")
    else:
        for d in diffs:
            print(d)


def find_differences(obj1: Any, obj2: Any, path: str = "") -> List[str]:
    diffs = []
    if type(obj1) != type(obj2):
        diffs.append(f"Type mismatch at {path or 'root'}: {type(obj1).__name__} vs {type(obj2).__name__}")
        return diffs
    if isinstance(obj1, dict):
        all_keys = set(obj1.keys()) | set(obj2.keys())
        for k in sorted(all_keys):
            p = f"{path}.{k}" if path else k
            if k not in obj1:
                diffs.append(f"Added at {p}: {obj2[k]}")
            elif k not in obj2:
                diffs.append(f"Removed at {p}: {obj1[k]}")
            else:
                diffs.extend(find_differences(obj1[k], obj2[k], p))
    elif isinstance(obj1, list):
        for i in range(max(len(obj1), len(obj2))):
            p = f"{path}[{i}]"
            if i >= len(obj1):
                diffs.append(f"Added at {p}: {obj2[i]}")
            elif i >= len(obj2):
                diffs.append(f"Removed at {p}: {obj1[i]}")
            else:
                diffs.extend(find_differences(obj1[i], obj2[i], p))
    elif obj1 != obj2:
        diffs.append(f"Changed at {path or 'root'}: {obj1} -> {obj2}")
    return diffs


def handle_json(args):
    actions = {
        "format": format_json,
        "validate": validate_json,
        "keys": list_keys,
        "diff": diff_json,
    }
    actions[args.action](args)
