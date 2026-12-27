import json
from pathlib import Path


def read_json(path: Path) -> dict | list:
    with open(path, encoding="utf-8") as f:
        file = json.load(f)

        return file
