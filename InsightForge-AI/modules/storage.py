import json
from pathlib import Path

FILE_PATH = Path("data/analyses.json")


def load_analyses():
    if not FILE_PATH.exists():
        return []

    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_analyses(data):
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)