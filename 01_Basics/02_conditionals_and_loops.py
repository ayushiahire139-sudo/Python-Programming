"""Conditionals (if/elif/else) and loops (for, while, break, continue)."""


def classify_grade(marks: int) -> str:
    """Return a letter grade for marks in the range 0-100."""
    if marks < 0 or marks > 100:
        return "Invalid"
    elif marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    return "F"


def is_prime(number: int) -> bool:
    """Check whether a number is prime using a for loop."""
    if number < 2:
        return False
    # Only test divisors up to sqrt(number) for efficiency
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def countdown(start: int) -> list[int]:
    """Generate a countdown list using a while loop."""
    result: list[int] = []
    current = start
    while current > 0:
        result.append(current)
        current -= 1
    return result


if __name__ == "__main__":
    print("=== Grade Classification ===")
    for score in [95, 83, 68, 45, 32]:
        print(f"  Marks: {score:3d} -> Grade: {classify_grade(score)}")

    print("\n=== Prime Numbers up to 30 ===")
    primes = [n for n in range(1, 31) if is_prime(n)]
    print(f"  {primes}")

    print("\n=== Loop with continue (skip multiples of 3) ===")
    filtered = []
    for n in range(1, 11):
        if n % 3 == 0:
            continue
        filtered.append(n)
    print(f"  {filtered}")

    print(f"\n=== Countdown from 5 ===\n  {countdown(5)}")
