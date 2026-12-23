"""Mini-Project 1: Safe CLI Calculator with interactive & demo modes."""

from collections.abc import Callable
import operator

OPERATIONS: dict[str, Callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "//": operator.floordiv,
    "%": operator.mod,
    "**": operator.pow,
}


def calculate(left: float, op: str, right: float) -> float:
    """Safely evaluate a binary arithmetic operation without using eval()."""
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operator: {op!r}. Choose from {list(OPERATIONS)}.")
    if op in ("/", "//", "%") and right == 0:
        raise ZeroDivisionError("Cannot divide or take modulus by zero.")
    return OPERATIONS[op](left, right)


def run_interactive() -> None:
    print("Interactive Calculator (type 'q' to quit). Format: 12.5 * 4")
    while True:
        raw = input(">> ").strip()
        if raw.lower() in ("q", "quit", "exit"):
            print("Goodbye!")
            break
        parts = raw.split()
        if len(parts) != 3:
            print("Please enter: <number> <operator> <number>")
            continue
        try:
            left, op, right = float(parts[0]), parts[1], float(parts[2])
            print(f"= {calculate(left, op, right)}")
        except (ValueError, ZeroDivisionError) as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    print("=== Safe Calculator Demo ===")
    samples = [(15, "+", 7), (10, "/", 4), (2, "**", 8), (10, "/", 0)]
    for a, op, b in samples:
        try:
            print(f"  {a} {op} {b} = {calculate(a, op, b)}")
        except (ValueError, ZeroDivisionError) as err:
            print(f"  {a} {op} {b} -> Error: {err}")
    # Uncomment below to run interactively:
    # run_interactive()
