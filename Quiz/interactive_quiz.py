import random
import time
import quizqs.quizqs as quizqs

print("Welcome to this Interactive Quiz!")
print("You will be asked a series of questions. Try to answer them correctly!")

Qsize = input("How many questions would you like to answer? (1-15): ")
while not Qsize or Qsize.strip() == "" or not Qsize.isdigit() or int(Qsize) < 1 or int(Qsize) > 15:
    print("Invalid input. Please enter a number between 1 and 15.")
    Qsize = input("How many questions would you like to answer? (1-15): ")

print(f"You have chosen to answer {Qsize} questions. Let's begin!")

def interactive_quiz():
    question_list = quizqs.questions

    if len(question_list) < int(Qsize):
        print("Not enough questions available!")
        return

    selected_questions = random.sample(question_list, int(Qsize))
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

    print(f"\nYour final score is {score} out of {int(Qsize)}.")


while True:
    interactive_quiz()

    play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()

    if play_again != "yes":
        print("Thanks for playing. Goodbye!")
        break