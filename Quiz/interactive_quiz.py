import random
import time
import quizqs.quizqs as quizqs

print("Welcome to this Interactive Quiz!")
print("You will be asked a series of questions. Try to answer them correctly!")


def interactive_quiz():
    question_list = quizqs.questions

    if len(question_list) < 10:
        print("Not enough questions available!")
        return

    selected_questions = random.sample(question_list, 10)
    score = 0

    for options in selected_questions:
        print("\n" + options["question"])

        for option in options["options"]:
            print(option)

        user_answer = input("Your answer (A/B/C/D): ").strip().upper()

        if user_answer == options["answer"].upper():
            print("Correct!")
            score += 1
            time.sleep(1)

        else:
            print(f"Wrong! The correct answer was {options['answer']}.")
            time.sleep(2)

    print(f"\nYour final score is {score} out of 10.")


while True:
    interactive_quiz()

    play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()

    if play_again != "yes":
        print("Thanks for playing. Goodbye!")
        break