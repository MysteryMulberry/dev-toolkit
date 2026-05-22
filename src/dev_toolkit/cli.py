import argparse
import sys


def create_parser():
    parser = argparse.ArgumentParser(
        prog="devtool",
        description="Developer Toolkit CLI - Everyday tools for developers",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    json_parser = subparsers.add_parser("json", help="JSON formatting and manipulation")
    json_parser.add_argument("action", choices=["format", "validate", "keys", "diff"], help="JSON action")
    json_parser.add_argument("file", nargs="?", help="Input file path")
    json_parser.add_argument("-i", "--indent", type=int, default=2, help="Indentation spaces")
    json_parser.add_argument("-s", "--sort-keys", action="store_true", help="Sort keys")
    json_parser.add_argument("-o", "--output", help="Output file path")
    json_parser.add_argument("file2", nargs="?", help="Second file for diff")

    text_parser = subparsers.add_parser("text", help="Text manipulation tools")
    text_parser.add_argument("action", choices=["count", "replace", "trim", "case", "unique", "sort"], help="Text action")
    text_parser.add_argument("file", nargs="?", help="Input file path")
    text_parser.add_argument("-f", "--find", help="Text to find")
    text_parser.add_argument("-r", "--replace", help="Replacement text")
    text_parser.add_argument("-c", "--case-type", choices=["upper", "lower", "title", "capitalize", "swap"], help="Case type")
    text_parser.add_argument("-o", "--output", help="Output file path")

    file_parser = subparsers.add_parser("file", help="File operations")
    file_parser.add_argument("action", choices=["rename", "find", "size", "tree", "clean"], help="File action")
    file_parser.add_argument("path", nargs="?", default=".", help="Target path")
    file_parser.add_argument("-p", "--pattern", default="*", help="Glob pattern")
    file_parser.add_argument("-r", "--recursive", action="store_true", help="Recursive")
    file_parser.add_argument("-n", "--dry-run", action="store_true", help="Dry run mode")

    hash_parser = subparsers.add_parser("hash", help="Hash generation tools")
    hash_parser.add_argument("action", choices=["md5", "sha1", "sha256", "sha512", "check"], help="Hash action")
    hash_parser.add_argument("file", nargs="?", help="Input file path")
    hash_parser.add_argument("-t", "--text", help="Text to hash directly")

    time_parser = subparsers.add_parser("time", help="Time utilities")
    time_parser.add_argument("action", choices=["now", "convert", "diff", "format"], help="Time action")
    time_parser.add_argument("-f", "--format", default="%Y-%m-%d %H:%M:%S", help="Time format string")
    time_parser.add_argument("-t", "--timestamp", type=int, help="Unix timestamp")
    time_parser.add_argument("--from-tz", default="UTC", help="Source timezone")
    time_parser.add_argument("--to-tz", default="UTC", help="Target timezone")

    color_parser = subparsers.add_parser("color", help="Color conversion tools")
    color_parser.add_argument("value", help="Color value to convert")
    color_parser.add_argument("-f", "--from-format", choices=["hex", "rgb", "hsl"], default="hex", help="Input format")

    return parser


def main():
    parser = create_parser()
    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(0)

    dispatch = {
        "json": "dev_toolkit.json_tools:handle_json",
        "text": "dev_toolkit.text_tools:handle_text",
        "file": "dev_toolkit.file_tools:handle_file",
        "hash": "dev_toolkit.hash_tools:handle_hash",
        "time": "dev_toolkit.time_tools:handle_time",
        "color": "dev_toolkit.color_tools:handle_color",
    }

    module_path, func_name = dispatch[args.command].rsplit(":", 1)
    import importlib
    module = importlib.import_module(module_path)
    handler = getattr(module, func_name)
    handler(args)


if __name__ == "__main__":
    main()
