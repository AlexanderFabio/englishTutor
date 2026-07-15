class ProfileUpdater:

    def update(self, student, evaluation):

        # -------------------------
        # Novas palavras aprendidas
        # -------------------------

        for word in evaluation.get("new_words", []):

            word = word.strip()

            if word and word not in student.learned_words:

                student.learned_words.append(word)

        # -------------------------
        # Novos erros encontrados
        # -------------------------

        for mistake in evaluation.get("mistakes", []):

            existing = None

            for m in student.mistakes:

                if m["word"] == mistake:

                    existing = m

                    break

            if existing:

                existing["times"] += 1

            else:

                student.mistakes.append({

                    "word": mistake,

                    "times": 1

                })

        # -------------------------
        # Evolução do aluno
        # -------------------------

        progress = evaluation.get("progress", "")

        if progress == "high":

            print("\nExcellent progress detected!")

        elif progress == "medium":

            print("\nGood progress!")

        elif progress == "low":

            print("\nKeep practicing!")

        student.save()