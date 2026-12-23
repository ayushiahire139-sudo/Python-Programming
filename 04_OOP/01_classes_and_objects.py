"""Classes, objects, attributes, instance methods, and __repr__."""


class Student:
    """Represents a university student with enrolled courses and marks."""

    university = "Sanjivani University"  # Class attribute shared by all instances

    def __init__(self, name: str, branch: str, year: int) -> None:
        self.name = name
        self.branch = branch
        self.year = year
        self.marks: dict[str, float] = {}

    def add_mark(self, subject: str, score: float) -> None:
        if not 0 <= score <= 100:
            raise ValueError("Score must be between 0 and 100.")
        self.marks[subject] = score

    def average_score(self) -> float:
        if not self.marks:
            return 0.0
        return sum(self.marks.values()) / len(self.marks)

    def __repr__(self) -> str:
        return f"Student(name={self.name!r}, branch={self.branch!r}, year={self.year})"


if __name__ == "__main__":
    ayushi = Student("Ayushi Ahire", "AI & Data Science", 3)
    ayushi.add_mark("Machine Learning", 92)
    ayushi.add_mark("Deep Learning", 89)
    ayushi.add_mark("DBMS & SQL", 94)

    print(ayushi)
    print(f"University : {ayushi.university}")
    print(f"Marks      : {ayushi.marks}")
    print(f"Average    : {ayushi.average_score():.2f}%")
