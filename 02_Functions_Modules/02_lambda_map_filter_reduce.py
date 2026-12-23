"""Functional programming helpers: lambda, map, filter, reduce, and sorting."""

from functools import reduce


def main() -> None:
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # map(): transform every element
    squares = list(map(lambda x: x ** 2, numbers))

    # filter(): keep elements that satisfy a condition
    evens = list(filter(lambda x: x % 2 == 0, numbers))

    # reduce(): combine elements cumulatively into a single value
    total = reduce(lambda acc, x: acc + x, numbers, 0)
    product_first_five = reduce(lambda acc, x: acc * x, numbers[:5], 1)

    print("=== map, filter, reduce ===")
    print(f"  Numbers : {numbers}")
    print(f"  Squares : {squares}")
    print(f"  Evens   : {evens}")
    print(f"  Sum     : {total}")
    print(f"  5!      : {product_first_five}")

    # Custom sorting using lambda as the key function
    students = [
        {"name": "Riya", "score": 82},
        {"name": "Ayushi", "score": 94},
        {"name": "Karan", "score": 76},
    ]
    ranked = sorted(students, key=lambda s: s["score"], reverse=True)
    print("\n=== Sorted by Score (Descending) ===")
    for rank, student in enumerate(ranked, start=1):
        print(f"  #{rank} {student['name']:8} - {student['score']}")


if __name__ == "__main__":
    main()
