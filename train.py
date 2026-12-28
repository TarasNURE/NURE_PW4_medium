import csv
import json
from pathlib import Path
from statistics import mean

BASE = Path(__file__).resolve().parent
LABELS = ["setosa", "versicolor", "virginica"]


def train(dataset=BASE / "iris.csv", output=BASE / "model.json"):
    with open(dataset, newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))[1:]
    training = [r for i, r in enumerate(rows) if i % 5 != 0]
    testing = [r for i, r in enumerate(rows) if i % 5 == 0]
    centers = {}
    for label in LABELS:
        items = [[float(v) for v in r[:4]] for r in training if r[4] == label]
        centers[label] = [round(mean(c), 6) for c in zip(*items)]
    model = {"centers": centers, "training_samples": len(training)}
    correct = sum(predict(model, [float(v) for v in r[:4]]) == r[4] for r in testing)
    model["accuracy"] = correct / len(testing)
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    Path(output).write_text(json.dumps(model, indent=2), encoding="utf-8")
    print(f"Training samples: {len(training)}")
    print(f"Test accuracy: {correct}/{len(testing)} = {model['accuracy']:.2%}")
    return model


def predict(model, features):
    return min(model["centers"], key=lambda label: sum(
        (a - b) ** 2 for a, b in zip(features, model["centers"][label])
    ))


if __name__ == "__main__":
    train()
