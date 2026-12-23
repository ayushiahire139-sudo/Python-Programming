"""String manipulation, slicing, common methods, and f-string formatting."""


def analyze_text(text: str) -> dict[str, int]:
    """Count characters, words, vowels, and digits in a string."""
    vowels = "aeiouAEIOU"
    return {
        "characters": len(text),
        "words": len(text.split()),
        "vowels": sum(1 for ch in text if ch in vowels),
        "digits": sum(1 for ch in text if ch.isdigit()),
    }


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forward and backward (ignoring case/spaces)."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    sample = "  Artificial Intelligence & Data Science 2026!  "
    stripped = sample.strip()

    print("=== String Methods & Slicing ===")
    print(f"  Original : {sample!r}")
    print(f"  Stripped : {stripped!r}")
    print(f"  Uppercase: {stripped.upper()}")
    print(f"  First 10 : {stripped[:10]}")
    print(f"  Reversed : {stripped[::-1]}")

    print("\n=== Text Analysis ===")
    stats = analyze_text(stripped)
    for key, value in stats.items():
        print(f"  {key.capitalize():12}: {value}")

    print("\n=== Palindrome Check ===")
    for phrase in ["Madam", "Never odd or even", "Machine Learning"]:
        print(f"  {phrase!r:22} -> {is_palindrome(phrase)}")
