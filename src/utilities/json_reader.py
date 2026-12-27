import json
from pathlib import Path


def read_json(file_path):

    project_root = Path(__file__).resolve().parents[2]

    full_path = project_root / file_path

    with open(full_path, "r", encoding="utf-8") as file:
        return json.load(file)