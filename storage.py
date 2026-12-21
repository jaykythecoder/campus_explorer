import json
from pathlib import Path


def save_json(records, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)

if __name__ == "__main__":
    save_json([{"name": "Sample"}], "output/test_save.json")
    with open("output/test_save.json", encoding="utf-8") as f:
        print(json.load(f))