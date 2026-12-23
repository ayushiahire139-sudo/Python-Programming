"""Working with lists (mutable), tuples (immutable), and sets (unique items)."""


def demo_lists() -> None:
    skills = ["Python", "SQL", "NumPy"]
    skills.append("Pandas")
    skills.insert(1, "Java")
    removed = skills.pop()

    print("=== Lists ===")
    print(f"  Skills : {skills}")
    print(f"  Popped : {removed}")
    print(f"  Sorted : {sorted(skills)}")


def demo_tuples() -> None:
    # Tuples are great for fixed records like coordinates or RGB colors
    point = (19.8762, 75.3433)
    latitude, longitude = point  # Tuple unpacking

    print("\n=== Tuples (Unpacking) ===")
    print(f"  Point: {point} -> Lat={latitude}, Lon={longitude}")


def demo_sets() -> None:
    ml_skills = {"Python", "NumPy", "Pandas", "Scikit-learn"}
    cv_skills = {"Python", "NumPy", "OpenCV", "MediaPipe"}

    print("\n=== Sets (Algebra Operations) ===")
    print(f"  Union (all)        : {sorted(ml_skills | cv_skills)}")
    print(f"  Intersection (both): {sorted(ml_skills & cv_skills)}")
    print(f"  Only in ML         : {sorted(ml_skills - cv_skills)}")
    print(f"  Symmetric diff     : {sorted(ml_skills ^ cv_skills)}")


if __name__ == "__main__":
    demo_lists()
    demo_tuples()
    demo_sets()
