"""Custom context managers (class & @contextmanager) and custom iterators."""

from collections.abc import Iterator
from contextlib import contextmanager
import time


class StepTimer:
    """Class-based context manager using __enter__ and __exit__."""

    def __init__(self, label: str) -> None:
        self.label = label
        self._start = 0.0

    def __enter__(self) -> "StepTimer":
        self._start = time.perf_counter()
        print(f"  -> Starting: {self.label}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        elapsed_ms = (time.perf_counter() - self._start) * 1000
        print(f"  <- Finished: {self.label} ({elapsed_ms:.3f} ms)")
        return False  # Do not suppress exceptions


@contextmanager
def managed_tag(tag: str) -> Iterator[None]:
    """Generator-based context manager using @contextmanager."""
    print(f"  <{tag}>")
    try:
        yield
    finally:
        print(f"  </{tag}>")


class EvenRange:
    """Custom iterator yielding even numbers from start up to limit (inclusive)."""

    def __init__(self, start: int, limit: int) -> None:
        self.current = start if start % 2 == 0 else start + 1
        self.limit = limit

    def __iter__(self) -> "EvenRange":
        return self

    def __next__(self) -> int:
        if self.current > self.limit:
            raise StopIteration
        value = self.current
        self.current += 2
        return value


if __name__ == "__main__":
    print("=== Class-based Context Manager ===")
    with StepTimer("Building list of squares"):
        squares = [x * x for x in range(1000)]
    print(f"  Computed {len(squares)} items")

    print("\n=== @contextmanager ===")
    with managed_tag("section"):
        print("    Inside managed block")

    print("\n=== Custom Iterator ===")
    print(" ", list(EvenRange(1, 12)))
