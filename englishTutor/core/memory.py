from core.database import Database


class Memory:

    def __init__(self, username):

        self.database = Database(

            f"conversations/{username.lower()}.json",

            []

        )

        self.history = self.database.load()

    def add_message(self, role, text):

        self.history.append({

            "role": role,

            "text": text

        })

        self.database.save(self.history)

    def get_history(self):

        return self.history