from core.memory import Memory


class MemoryAgent:

    def __init__(self, username):

        self.memory = Memory(username)

    def remember_user(self, message):

        self.memory.add_message(
            "user",
            message
        )

    def remember_assistant(self, message):

        self.memory.add_message(
            "assistant",
            message
        )

    def get_history(self):

        return self.memory.get_history()