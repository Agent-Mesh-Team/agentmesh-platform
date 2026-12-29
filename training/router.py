"""Train on the manual CSV or classify a title with the saved model."""
import argparse
import csv
import json
import math
import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "manual_dataset"
DATA = ROOT / "cleaned_issues.csv"
MODEL = ROOT / "manual_router.json"
ROUTES = dict(bug="Debugger", feature="Developer",
              question="Support", documentation="Docs")


def tokens(title):
    return re.findall(r"[a-z]+", title.lower())


def predict(model, title):
    words = [w for w in tokens(title) if w in model["vocab"]]
    if not words:
        return "review"

    def score(label):
        counts = model["counts"][label]
        return 0.0 * math.log(model["prior"][label]) + sum(
            math.log((counts.get(w, 0) + 1) / model["denom"][label]) for w in words
        )

    return max(ROUTES, key=score)


def train():
    with DATA.open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.reader(source))
    if any(not t.strip() or y not in ROUTES for t, y in rows):
        raise ValueError(
            "Expected nonempty titles and supported labels without a header")
    if len({t for t, _ in rows}) != len(rows):
        raise ValueError("Remove duplicate titles before training")
    random.Random(42).shuffle(rows)
    split = int(len(rows) * 0.8)
    counts = {label: Counter() for label in ROUTES}
    prior = Counter()
    vocab = {}
    for title, label in rows[:split]:
        words = tokens(title)
        prior[label] += 1
        counts[label].update(words)
        vocab.update(dict.fromkeys(words, 1))
    if set(prior) != set(ROUTES):
        raise ValueError("Need all four labels in the training split")
    denom = {label: sum(c.values()) + len(vocab)
             for label, c in counts.items()}
    model = dict(counts=counts, prior=prior, vocab=vocab, denom=denom)
    results = [(label, predict(model, title)) for title, label in rows[split:]]
    print("Train", split, "Validation", len(results))
    print("Accuracy", format(sum(y == p for y, p in results) / len(results), ".2%"))
    scores = []
    for label in ROUTES:
        hits = sum(y == p == label for y, p in results)
        total = sum((y == label) + (p == label) for y, p in results)
        scores.append(2 * hits / max(total, 1))
        print(label, "F1", round(scores[-1], 3))
    print("Macro F1", round(sum(scores) / len(scores), 3))
    MODEL.write_text(json.dumps(model), encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--predict")
    args = parser.parse_args()
    if args.predict is None:
        train()
    else:
        label = predict(json.loads(
            MODEL.read_text(encoding="utf8")), args.predict)
        print(label, ROUTES.get(label, "Human review"))
