"""Advanced Python: decorators (wrapping behavior) and generators (lazy streams)."""

from collections.abc import Callable, Iterator
from functools import wraps
import time
from typing import Any


def measure_time(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator that logs how long a function takes to run."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"  [timer] {func.__name__} took {elapsed_ms:.3f} ms")
        return result

    return wrapper


@measure_time
def sum_of_squares(limit: int) -> int:
    return sum(i * i for i in range(limit))


def fibonacci_stream(count: int) -> Iterator[int]:
    """Generator yielding Fibonacci numbers one at a time using O(1) memory."""
    a, b = 0, 1
    for _ in range(count):
        yield a
        a, b = b, a + b


def batch_reader(items: list[Any], batch_size: int) -> Iterator[list[Any]]:
    """Yield fixed-size batches—useful for ML dataset loading."""
    for start in range(0, len(items), batch_size):
        yield items[start : start + batch_size]


if __name__ == "__main__":
    print("=== Decorator ===")
    total = sum_of_squares(10_000)
    print(f"  Result: {total}")

    print("\n=== Fibonacci Generator ===")
    print(" ", list(fibonacci_stream(10)))

    print("\n=== Mini-Batch Generator ===")
    samples = list(range(1, 11))
    for batch_idx, batch in enumerate(batch_reader(samples, batch_size=3), start=1):
        print(f"  Batch {batch_idx}: {batch}")
