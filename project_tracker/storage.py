import json
from pathlib import Path


class JSONStorage:

    def __init__(self, filename="data/tracker.json"):
        self.filename = Path(filename)

    def load(self):
        if not self.filename.exists():
            return {
                "users": [],
                "projects": []
            }

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Invalid data format.")

            data.setdefault("users", [])
            data.setdefault("projects", [])

            return data

        except json.JSONDecodeError:
            raise ValueError("The JSON file is corrupted.")

    def save(self, data):
        self.filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        temporary_file = self.filename.with_suffix(".tmp")

        with open(temporary_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        temporary_file.replace(self.filename)
