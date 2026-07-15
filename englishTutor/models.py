from core.database import Database


class Student:

    def __init__(self, name):

        self.file = f"users/{name.lower()}.json"

        default_user = {

            "name": name,

            "level": "A1",

            "goals": [],

            "difficulties": [],

            "learned_words": [],

            "mistakes": []

        }

        self.database = Database(
            self.file,
            default_user
        )

        data = self.database.load()

        self.name = data["name"]

        self.level = data["level"]

        self.goals = data["goals"]

        self.difficulties = data["difficulties"]

        self.learned_words = data["learned_words"]

        self.mistakes = data["mistakes"]

    def save(self):

        data = {

            "name": self.name,

            "level": self.level,

            "goals": self.goals,

            "difficulties": self.difficulties,

            "learned_words": self.learned_words,

            "mistakes": self.mistakes

        }

        self.database.save(data)