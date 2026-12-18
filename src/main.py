"""Entry point for the console-based Quiz Application."""
from pathlib import Path
from .quiz import QuizManager
from .user import UserManager
from .utils import get_int_input, get_non_empty_input

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def create_quiz(quiz_manager):
    print("\n--- Create a Quiz ---")
    title = get_non_empty_input("Enter quiz title: ")
    try:
        quiz = quiz_manager.create_quiz(title)
        count = get_int_input("How many questions? ", minimum=1)
        for number in range(1, count + 1):
            print(f"\nQuestion {number}")
            question = get_non_empty_input("Enter question: ")
            option_count = get_int_input("Number of options (minimum 2): ", minimum=2)
            options = [
                get_non_empty_input(f"Option {i}: ")
                for i in range(1, option_count + 1)
            ]
            correct = get_int_input(
                f"Correct option number (1-{option_count}): ",
                minimum=1,
                maximum=option_count
            )
            quiz.add_question(question, options, correct)
            quiz_manager.save_quizzes()
        print(f"\nQuiz '{quiz.title}' created successfully.")
    except ValueError as exc:
        print(f"Error: {exc}")


def view_quizzes(quiz_manager):
    print("\n--- All Quizzes ---")
    quizzes = quiz_manager.get_all_quizzes()
    if not quizzes:
        print("No quizzes available.")
        return
    for index, quiz in enumerate(quizzes, start=1):
        print(f"{index}. {quiz.title} ({len(quiz.questions)} questions)")


def search_quizzes(quiz_manager):
    term = get_non_empty_input("\nEnter a title or keyword to search: ")
    results = quiz_manager.search_quizzes(term)
    if not results:
        print("No matching quizzes found.")
        return
    print("\n--- Search Results ---")
    for quiz in results:
        print(f"- {quiz.title} ({len(quiz.questions)} questions)")


def take_quiz(quiz_manager, user_manager):
    quizzes = quiz_manager.get_all_quizzes()
    if not quizzes:
        print("\nNo quizzes are available. Create a quiz first.")
        return
    view_quizzes(quiz_manager)
    selection = get_int_input(
        "\nSelect quiz number: ", minimum=1, maximum=len(quizzes)
    )
    quiz = quizzes[selection - 1]
    if not quiz.questions:
        print("This quiz has no questions yet.")
        return

    username = get_non_empty_input("Enter your name: ")
    score = 0
    print(f"\n--- Taking: {quiz.title} ---")
    for number, question in enumerate(quiz.questions, start=1):
        print(f"\n{number}. {question['question']}")
        for option_number, option in enumerate(question["options"], start=1):
            print(f"   {option_number}. {option}")
        answer = get_int_input(
            "Your answer (option number): ",
            minimum=1,
            maximum=len(question["options"])
        )
        if answer == question["correct_answer"]:
            print("Correct!")
            score += 1
        else:
            print(
                "Incorrect. Correct answer: "
                f"{question['options'][question['correct_answer'] - 1]}"
            )

    total = len(quiz.questions)
    print(f"\nQuiz completed! Score: {score}/{total}")
    user_manager.record_score(username, quiz.title, score, total)


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    quiz_manager = QuizManager(DATA_DIR / "quizzes.json")
    user_manager = UserManager(DATA_DIR / "users.json")

    while True:
        print("\n========== QUIZ APPLICATION ==========")
        print("1. Create a new quiz")
        print("2. Take a quiz")
        print("3. View all quizzes")
        print("4. Search for quizzes")
        print("5. Exit")
        choice = get_int_input("Choose an option (1-5): ", minimum=1, maximum=5)

        try:
            if choice == 1:
                create_quiz(quiz_manager)
            elif choice == 2:
                take_quiz(quiz_manager, user_manager)
            elif choice == 3:
                view_quizzes(quiz_manager)
            elif choice == 4:
                search_quizzes(quiz_manager)
            else:
                print("Goodbye!")
                break
        except (OSError, ValueError) as exc:
            print(f"An error occurred: {exc}")


if __name__ == "__main__":
    main()
