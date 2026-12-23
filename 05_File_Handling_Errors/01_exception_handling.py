"""Exception handling: try/except/else/finally and custom exceptions."""


class InvalidMarksError(ValueError):
    """Raised when student marks fall outside the valid 0-100 range."""


def parse_and_validate_mark(raw_value: str) -> float:
    """Convert text to a validated numeric mark."""
    mark = float(raw_value)
    if not 0 <= mark <= 100:
        raise InvalidMarksError(f"Marks must be 0-100, got {mark}.")
    return mark


def safe_divide(a: float, b: float) -> float | None:
    """Demonstrate try / except / else / finally."""
    try:
        result = a / b
    except ZeroDivisionError:
        print("  Error: Cannot divide by zero.")
        return None
    else:
        print(f"  Division succeeded: {a} / {b} = {result:.2f}")
        return result
    finally:
        print("  [finally] Division attempt finished.")


if __name__ == "__main__":
    print("=== try / except / else / finally ===")
    safe_divide(10, 4)
    safe_divide(10, 0)

    print("\n=== Custom Exception ===")
    for value in ["88.5", "110", "abc"]:
        try:
            valid = parse_and_validate_mark(value)
            print(f"  {value!r:6} -> Valid mark: {valid}")
        except InvalidMarksError as err:
            print(f"  {value!r:6} -> InvalidMarksError: {err}")
        except ValueError:
            print(f"  {value!r:6} -> ValueError: Not a valid number.")
