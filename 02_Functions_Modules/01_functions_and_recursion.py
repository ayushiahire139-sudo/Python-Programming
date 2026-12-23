"""Functions, default arguments, *args/**kwargs, and recursion."""


def greet(name: str, role: str = "AI/ML Learner") -> str:
    """Demonstrate default and keyword arguments."""
    return f"Hello, {name}! Welcome as a {role}."


def summarize_scores(*scores: float, **metadata: str) -> dict:
    """Accept a variable number of positional scores and keyword metadata."""
    average = sum(scores) / len(scores) if scores else 0.0
    return {
        "count": len(scores),
        "average": round(average, 2),
        "metadata": metadata,
    }


def factorial(n: int) -> int:
    """Compute n! recursively."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def fibonacci(n: int, memo: dict[int, int] | None = None) -> int:
    """Compute the nth Fibonacci number using recursion with memoization."""
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    print("=== Default & Variable Arguments ===")
    print(" ", greet("Ayushi"))
    print(" ", greet(name="Ayushi", role="AI & DS Developer"))
    print(" ", summarize_scores(88, 92, 79, 95, subject="Machine Learning", semester="5th"))

    print("\n=== Recursion Examples ===")
    print(f"  factorial(5) = {factorial(5)}")
    fib_seq = [fibonacci(i) for i in range(10)]
    print(f"  First 10 Fibonacci numbers: {fib_seq}")
