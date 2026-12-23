"""Dictionaries, nested lookups, and list/dict/set comprehensions."""


def word_frequency(sentence: str) -> dict[str, int]:
    """Build a word frequency dictionary using dict.get()."""
    counts: dict[str, int] = {}
    for word in sentence.lower().split():
        cleaned = word.strip(".,!?")
        counts[cleaned] = counts.get(cleaned, 0) + 1
    return counts


if __name__ == "__main__":
    # Safe lookup with .get()
    student = {"name": "Ayushi", "branch": "AI & DS", "year": 3}
    print("=== Dictionary Basics ===")
    print(f"  Name  : {student['name']}")
    print(f"  Minor : {student.get('minor', 'Not specified')}")

    # Word frequency
    text = "Python makes data science fun, and Python makes AI accessible!"
    print("\n=== Word Frequency ===")
    print(" ", word_frequency(text))

    # Comprehensions (concise, readable alternatives to simple loops)
    even_squares = [n ** 2 for n in range(1, 11) if n % 2 == 0]
    square_map = {n: n ** 2 for n in range(1, 6)}
    unique_lengths = {len(word) for word in text.split()}

    print("\n=== Comprehensions ===")
    print(f"  List comp (even squares): {even_squares}")
    print(f"  Dict comp (n -> n^2)    : {square_map}")
    print(f"  Set comp (word lengths) : {sorted(unique_lengths)}")
