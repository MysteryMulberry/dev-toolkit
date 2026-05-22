import sys
import time
from typing import Optional


class ProgressBar:
    def __init__(self, total: int, width: int = 40, prefix: str = "", suffix: str = "", fill: str = "█"):
        self.total = total
        self.width = width
        self.prefix = prefix
        self.suffix = suffix
        self.fill = fill
        self.iteration = 0
        self.start_time: Optional[float] = None

    def __enter__(self):
        self.start_time = time.time()
        return self

    def __exit__(self, *args):
        self.update(self.total)
        print()

    def update(self, iteration: Optional[int] = None):
        self.iteration = iteration if iteration is not None else self.iteration + 1
        percent = self.iteration / self.total
        filled = int(self.width * percent)
        bar = self.fill * filled + "-" * (self.width - filled)
        elapsed = time.time() - self.start_time if self.start_time else 0
        eta = (elapsed / self.iteration * (self.total - self.iteration)) if self.iteration > 0 else 0
        sys.stdout.write(f"\r{self.prefix} |{bar}| {percent:6.1%} {self.suffix} ETA:{eta:5.1f}s")
        sys.stdout.flush()

    def __iter__(self):
        self.start_time = time.time()
        for i in range(self.total):
            self.iteration = i
            self.update(i)
            yield i
        print()


def spinner(message: str = "Loading", duration: float = 5.0):
    chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        sys.stdout.write(f"\r{message} {chars[i % len(chars)]}")
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    sys.stdout.write(f"\r{message} ✓\n")
