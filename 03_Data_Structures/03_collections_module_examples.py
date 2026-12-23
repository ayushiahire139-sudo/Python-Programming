"""Practical examples from Python's collections module."""

from collections import Counter, defaultdict, deque, namedtuple


def main() -> None:
    # 1. Counter: fast frequency counting
    topics = ["ML", "DL", "CV", "ML", "NLP", "ML", "CV", "RAG"]
    topic_counts = Counter(topics)
    print("=== Counter ===")
    print(f"  Counts: {dict(topic_counts)}")
    print(f"  Top 2 : {topic_counts.most_common(2)}")

    # 2. defaultdict: automatic default values for missing keys
    grouped_projects: defaultdict[str, list[str]] = defaultdict(list)
    pairs = [
        ("CV", "Facial Beauty Analyzer"),
        ("RAG", "AI PDF Assistant"),
        ("CV", "Object Detection"),
    ]
    for category, project in pairs:
        grouped_projects[category].append(project)
    print("\n=== defaultdict ===")
    for cat, items in grouped_projects.items():
        print(f"  {cat}: {items}")

    # 3. deque: fast O(1) appends and pops from both ends
    queue = deque(["task1", "task2", "task3"])
    queue.appendleft("urgent_task")
    first = queue.popleft()
    print("\n=== deque ===")
    print(f"  Processed first: {first}, Remaining queue: {list(queue)}")

    # 4. namedtuple: lightweight readable immutable records
    Metric = namedtuple("Metric", ["model", "accuracy", "f1_score"])
    best = Metric(model="RandomForest", accuracy=0.94, f1_score=0.93)
    print("\n=== namedtuple ===")
    print(f"  Model={best.model}, Accuracy={best.accuracy:.2f}, F1={best.f1_score:.2f}")


if __name__ == "__main__":
    main()
