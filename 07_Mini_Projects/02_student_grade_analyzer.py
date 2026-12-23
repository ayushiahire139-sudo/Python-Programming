"""Mini-Project 2: Student Grade Analyzer using dataclasses and clean formatting."""

from dataclasses import dataclass


@dataclass
class StudentRecord:
    name: str
    scores: dict[str, float]

    @property
    def average(self) -> float:
        return sum(self.scores.values()) / len(self.scores) if self.scores else 0.0

    @property
    def grade(self) -> str:
        avg = self.average
        if avg >= 90:
            return "A+"
        if avg >= 80:
            return "A"
        if avg >= 70:
            return "B"
        if avg >= 60:
            return "C"
        if avg >= 40:
            return "D"
        return "F"

    @property
    def status(self) -> str:
        return "Pass" if self.average >= 40 else "Fail"


def print_report(records: list[StudentRecord]) -> None:
    print("=== Student Grade Analyzer ===")
    print(f"{'Name':<8} | {'Average':>7} | {'Grade':<5} | Status")
    print("-" * 36)
    for r in records:
        print(f"{r.name:<8} | {r.average:7.2f} | {r.grade:<5} | {r.status}")

    class_avg = sum(r.average for r in records) / len(records)
    topper = max(records, key=lambda r: r.average)
    print(f"Class Average: {class_avg:.2f}")
    print(f"Top Performer: {topper.name} ({topper.average:.2f}%)")


if __name__ == "__main__":
    sample_students = [
        StudentRecord("Ayushi", {"ML": 94, "DL": 90, "SQL": 91}),
        StudentRecord("Riya", {"ML": 82, "DL": 79, "SQL": 85}),
        StudentRecord("Karan", {"ML": 65, "DL": 68, "SQL": 69}),
        StudentRecord("Meera", {"ML": 46, "DL": 50, "SQL": 48}),
    ]
    print_report(sample_students)
