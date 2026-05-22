import sys
from datetime import datetime, timezone, timedelta
from typing import Optional

try:
    from zoneinfo import ZoneInfo
except ImportError:
    from backports.zoneinfo import ZoneInfo


def now_time(args):
    if args.from_tz != "UTC":
        tz = ZoneInfo(args.from_tz)
        dt = datetime.now(tz)
    else:
        dt = datetime.now(timezone.utc)
    print(dt.strftime(args.format))


def convert_time(args):
    if args.timestamp:
        dt = datetime.fromtimestamp(args.timestamp, tz=timezone.utc)
        if args.to_tz != "UTC":
            tz = ZoneInfo(args.to_tz)
            dt = dt.astimezone(tz)
        print(dt.strftime(args.format))
    else:
        print("Provide --timestamp for conversion", file=sys.stderr)
        sys.exit(1)


def diff_time(args):
    t1 = input("First time (YYYY-MM-DD HH:MM:SS): ").strip()
    t2 = input("Second time (YYYY-MM-DD HH:MM:SS): ").strip()
    dt1 = datetime.strptime(t1, "%Y-%m-%d %H:%M:%S")
    dt2 = datetime.strptime(t2, "%Y-%m-%d %H:%M:%S")
    delta = abs(dt2 - dt1)
    days = delta.days
    hours, remainder = divmod(delta.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    print(f"Difference: {days}d {hours}h {minutes}m {seconds}s")


def format_time(args):
    if args.timestamp:
        dt = datetime.fromtimestamp(args.timestamp, tz=timezone.utc)
        print(dt.strftime(args.format))
    else:
        dt = datetime.now(timezone.utc)
        print(dt.strftime(args.format))


def handle_time(args):
    actions = {
        "now": now_time,
        "convert": convert_time,
        "diff": diff_time,
        "format": format_time,
    }
    actions[args.action](args)
