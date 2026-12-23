"""Inheritance, super(), method overriding, and polymorphism."""


class MLModel:
    """Base class for a generic machine learning model."""

    def __init__(self, name: str) -> None:
        self.name = name

    def predict(self, data: list[float]) -> str:
        raise NotImplementedError("Subclasses must implement predict().")

    def describe(self) -> str:
        return f"Model: {self.name}"


class LinearRegressionModel(MLModel):
    def __init__(self, slope: float, intercept: float) -> None:
        super().__init__("Linear Regression")
        self.slope = slope
        self.intercept = intercept

    def predict(self, data: list[float]) -> str:
        outputs = [round(self.slope * x + self.intercept, 2) for x in data]
        return f"Continuous predictions: {outputs}"


class ThresholdClassifier(MLModel):
    def __init__(self, threshold: float = 0.5) -> None:
        super().__init__("Binary Classifier")
        self.threshold = threshold

    def predict(self, data: list[float]) -> str:
        labels = [1 if x >= self.threshold else 0 for x in data]
        return f"Class labels: {labels}"


def run_evaluation(models: list[MLModel], sample: list[float]) -> None:
    """Polymorphism: same interface (.predict) behaves differently per subclass."""
    for model in models:
        print(f"  {model.describe():25} -> {model.predict(sample)}")


if __name__ == "__main__":
    models = [
        LinearRegressionModel(slope=2.0, intercept=1.5),
        ThresholdClassifier(threshold=0.6),
    ]
    print("=== Polymorphism in Action ===")
    run_evaluation(models, [0.2, 0.55, 0.75, 1.0])
