import os
import json

from agents.orchestrator import Orchestrator


def first_registration(name):

    print(f"\nNice to meet you, {name}!")

    print("\nLet's configure your learning profile.")

    print("\nChoose your English level:")

    levels = [
        "A1",
        "A2",
        "B1",
        "B2",
        "C1",
        "C2"
    ]

    for i, level in enumerate(levels, start=1):
        print(f"{i} - {level}")

    level = levels[int(input("\nOption: ")) - 1]

    print("\nWhat is your main goal?")

    goals = [
        "Conversation",
        "Travel",
        "Interviews",
        "Business English"
    ]

    for i, goal in enumerate(goals, start=1):
        print(f"{i} - {goal}")

    goal = goals[int(input("\nOption: ")) - 1]

    print("\nWhat is your biggest difficulty?")

    difficulties = [
        "Grammar",
        "Vocabulary",
        "Listening",
        "Speaking",
        "Phrasal Verbs"
    ]

    for i, diff in enumerate(difficulties, start=1):
        print(f"{i} - {diff}")

    difficulty = difficulties[int(input("\nOption: ")) - 1]

    profile = {

        "name": name,

        "level": level,

        "goals": [goal],

        "difficulties": [difficulty],

        "learned_words": [],

        "mistakes": []

    }

    os.makedirs("users", exist_ok=True)

    with open(

        f"users/{name.lower()}.json",

        "w",

        encoding="utf-8"

    ) as f:

        json.dump(

            profile,

            f,

            indent=4,

            ensure_ascii=False

        )


def main():

    print("=" * 40)

    print("      English Mentor")

    print("=" * 40)

    print()

    print("Hello!")

    print("I'm your personal English tutor.")

    name = input("\nWhat's your name? ").strip().title()

    user_file = f"users/{name.lower()}.json"

    if os.path.exists(user_file):

        print(f"\nWelcome back, {name}!")

    else:

        first_registration(name)

        print("\nYour profile has been created!")

    agent = Orchestrator(name)

    print("\nLet's start practicing!")

    while True:

        user = input(f"\n{name}: ")

        if user.lower() == "sair":

            break

        response = agent.handle_message(user)

        print("\nTutor:\n")

        print(response)


if __name__ == "__main__":

    main()