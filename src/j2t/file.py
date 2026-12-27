import json
from pathlib import Path


def read_json(path: Path) -> str:
    with open(path) as f:
        file = json.load(f)

        return file
