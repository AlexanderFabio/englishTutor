from core.llm import LLM
from prompts.prompt import PromptBuilder


class TutorAgent:

    def __init__(self):

        self.llm = LLM()

        self.builder = PromptBuilder()

    def answer(self, student, history, message):

        prompt = self.builder.build(

            student,

            history,

            message

        )

        response = self.llm.generate(prompt)

        return response