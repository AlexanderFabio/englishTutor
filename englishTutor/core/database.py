import json
import os


class Database:

    def __init__(self, path, default_data):

        self.path = path
        self.default_data = default_data

        folder = os.path.dirname(path)

        if folder:
            os.makedirs(folder, exist_ok=True)

        if not os.path.exists(path):

            with open(path, "w", encoding="utf-8") as f:

                json.dump(
                    default_data,
                    f,
                    indent=4,
                    ensure_ascii=False
                )

    def load(self):

        with open(self.path, "r", encoding="utf-8") as f:

            return json.load(f)

    def save(self, data):

        with open(self.path, "w", encoding="utf-8") as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )