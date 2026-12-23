"""Modern Python: type hints, dataclasses, sorting, and immutability."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ModelResult:
    """Immutable record storing evaluation metrics for an ML experiment."""

    model_name: str
    accuracy: float
    precision: float
    recall: float
    tags: tuple[str, ...] = field(default_factory=tuple)

    @property
    def f1_score(self) -> float:
        denom = self.precision + self.recall
        if denom == 0:
            return 0.0
        return round(2 * self.precision * self.recall / denom, 4)


def select_best_model(results: list[ModelResult]) -> ModelResult:
    """Return the experiment with the highest F1 score."""
    if not results:
        raise ValueError("Results list cannot be empty.")
    return max(results, key=lambda r: r.f1_score)


if __name__ == "__main__":
    experiments = [
        ModelResult("Logistic Regression", 0.86, 0.85, 0.83, ("baseline",)),
        ModelResult("Random Forest", 0.92, 0.91, 0.90, ("ensemble", "tuned")),
        ModelResult("Gradient Boosting", 0.94, 0.93, 0.94, ("ensemble", "best")),
    ]

    print("=== Experiment Leaderboard ===")
    for exp in sorted(experiments, key=lambda r: r.f1_score, reverse=True):
        print(f"  {exp.model_name:20} | Acc={exp.accuracy:.2f} | F1={exp.f1_score:.4f} | Tags={list(exp.tags)}")

    winner = select_best_model(experiments)
    print(f"\nBest Model: {winner.model_name} (F1 = {winner.f1_score:.4f})")
