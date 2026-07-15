import json


class EvaluationPromptBuilder:

    def build(self, student, message, tutor_response):

        profile = {

            "level": student.level,

            "known_words": student.learned_words,

            "known_mistakes": student.mistakes

        }

        prompt = f"""
You are an English learning evaluator.

Your job is NOT to teach.

Your only job is to analyze the interaction between the student and the teacher.

Student profile:

{json.dumps(profile, indent=2)}

Student message:

{message}

Teacher response:

{tutor_response}

Return ONLY a valid JSON.

Do not explain anything.

The JSON must follow EXACTLY this schema:

{{
    "new_words": [],
    "mistakes": [],
    "grammar_topics": [],
    "progress": "low|medium|high"
}}

Rules:

- "new_words" must contain only words or expressions that the teacher explicitly taught.

- "mistakes" must contain only REAL grammar mistakes made by the student.

- If there were no mistakes, return an empty list.

- Never invent mistakes.

- Never return markdown.

- Return ONLY JSON.
"""

        return prompt