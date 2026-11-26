"""Compute precision and recall separately for each classification label."""
import argparse
import json
from pathlib import Path


def run(data):
    labels = sorted({label for pair in data for label in pair})
    result = {}
    for label in labels:
        hits = sum(a == b == label for a, b in data)
        actual = sum(a == label for a, b in data)
        predicted = sum(b == label for a, b in data)
        result[label] = {"precision": hits / predicted if predicted else None,
                         "recall": hits / actual if actual else None}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(run(data), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError, AttributeError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
