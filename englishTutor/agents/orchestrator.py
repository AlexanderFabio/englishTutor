from agents.memory_agent import MemoryAgent
from agents.tutor_agent import TutorAgent
from agents.evaluator_agent import EvaluatorAgent

from models import Student
from core.profile_updater import ProfileUpdater


class Orchestrator:

    def __init__(self, username):

        self.student = Student(username)

        self.memory = MemoryAgent(username)

        self.tutor = TutorAgent()

        self.evaluator = EvaluatorAgent()

        self.profile = ProfileUpdater()

    def handle_message(self, message):

        # Salva mensagem do aluno
        self.memory.remember_user(message)

        # Recupera histórico
        history = self.memory.get_history()

        # Tutor responde
        answer = self.tutor.answer(

            self.student,

            history,

            message

        )

        # Avaliador analisa toda a interação
        evaluation = self.evaluator.evaluate(

            self.student,

            message,

            answer

        )

        # Apenas para debug
        print("\n========== EVALUATION ==========")
        print(evaluation)
        print("================================\n")

        # Atualiza progresso (na próxima sprint será melhorado)
        self.profile.update(

            self.student,

            evaluation

        )

        # Salva resposta
        self.memory.remember_assistant(answer)

        return answer