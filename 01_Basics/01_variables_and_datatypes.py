"""Variables, data types, type conversion, and basic operators in Python."""


def demonstrate_data_types() -> None:
    """Show core built-in data types and how to inspect them."""
    student_name = "Ayushi Ahire"        # str: text
    year = 3                             # int: whole number
    cgpa = 8.92                          # float: decimal number
    is_enrolled = True                   # bool: True / False
    current_project = None               # NoneType: absence of value

    values = [student_name, year, cgpa, is_enrolled, current_project]
    print("=== Built-in Data Types ===")
    for item in values:
        print(f"  Value: {item!r:18} -> Type: {type(item).__name__}")


def demonstrate_casting_and_operators() -> None:
    """Show type conversion and arithmetic/comparison operators."""
    raw_score = "87"
    numeric_score = int(raw_score)       # str -> int
    bonus = 4.5
    final_score = numeric_score + bonus  # int + float -> float

    print("\n=== Type Casting & Operators ===")
    print(f"  Raw string: {raw_score!r}, After int(): {numeric_score}")
    print(f"  Final score with bonus: {final_score}")
    print(f"  Floor division (17 // 5): {17 // 5}")
    print(f"  Modulus        (17 % 5):  {17 % 5}")
    print(f"  Power          (2 ** 5):  {2 ** 5}")
    print(f"  Distinction?   (>= 75):   {final_score >= 75}")


if __name__ == "__main__":
    demonstrate_data_types()
    demonstrate_casting_and_operators()
