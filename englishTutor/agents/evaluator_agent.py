import json

from core.llm import LLM
from prompts.evaluation_prompt import EvaluationPromptBuilder


class EvaluatorAgent:

    def __init__(self):

        self.llm = LLM()

        self.builder = EvaluationPromptBuilder()

    def evaluate(self, student, message, tutor_response):

        prompt = self.builder.build(

            student,

            message,

            tutor_response

        )

        response = self.llm.generate(prompt)

        print("\n========== RAW RESPONSE ==========")
        print(response)
        print("==================================\n")

        response = response.strip()

        response = response.replace("```json", "")

        response = response.replace("```", "")

        response = response.strip()

        try:

            return json.loads(response)

        except Exception as e:

            print("Erro ao interpretar JSON:", e)

            return {

                "new_words": [],

                "mistakes": [],

                "grammar_topics": [],

                "progress": "medium",

                "confidence": 0.0

            }