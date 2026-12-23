"""Reading and writing Text, JSON, and CSV files cleanly using pathlib & tempfile."""

import csv
import json
from pathlib import Path
import tempfile


def demo_text_file(base_dir: Path) -> None:
    path = base_dir / "notes.txt"
    path.write_text("Line 1: Python File Handling\nLine 2: Always use context managers!\n", encoding="utf-8")
    print("=== Text File ===")
    print(path.read_text(encoding="utf-8").strip())


def demo_json_file(base_dir: Path) -> None:
    profile = {
        "name": "Ayushi Ahire",
        "branch": "AI & Data Science",
        "skills": ["Python", "SQL", "Scikit-learn", "OpenCV"],
    }
    path = base_dir / "profile.json"
    with path.open("w", encoding="utf-8") as f:
        json.dump(profile, f, indent=2)

    with path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)
    print("\n=== JSON File ===")
    print(f"  Loaded: {loaded}")


def demo_csv_file(base_dir: Path) -> None:
    rows = [
        {"name": "Ayushi", "subject": "ML", "score": 93},
        {"name": "Riya", "subject": "DL", "score": 88},
        {"name": "Karan", "subject": "SQL", "score": 81},
    ]
    path = base_dir / "scores.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "subject", "score"])
        writer.writeheader()
        writer.writerows(rows)

    print("\n=== CSV File ===")
    with path.open("r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            print(f"  {row['name']:8} | {row['subject']:4} | {row['score']}")


if __name__ == "__main__":
    # Use a temporary directory so running this demo leaves no stray files behind.
    with tempfile.TemporaryDirectory() as tmp:
        workspace = Path(tmp)
        demo_text_file(workspace)
        demo_json_file(workspace)
        demo_csv_file(workspace)
