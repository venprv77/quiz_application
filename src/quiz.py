"""Quiz model and quiz operations."""
from pathlib import Path
from .utils import load_json, save_json


class Quiz:
    """Represents a multiple-choice quiz."""

    def __init__(self, title, questions=None, quiz_id=None):
        self.title = title.strip()
        self.questions = questions if questions is not None else []
        self.quiz_id = quiz_id

    def add_question(self, question_text, options, correct_answer):
        """Add a validated multiple-choice question.

        correct_answer is a 1-based option number.
        """
        question_text = question_text.strip()
        options = [option.strip() for option in options]
        if not question_text:
            raise ValueError("Question text cannot be empty.")
        if len(options) < 2:
            raise ValueError("A question must have at least two options.")
        if any(not option for option in options):
            raise ValueError("Options cannot be empty.")
        if len(set(option.casefold() for option in options)) != len(options):
            raise ValueError("Duplicate options are not allowed.")
        if not isinstance(correct_answer, int) or not 1 <= correct_answer <= len(options):
            raise ValueError("Correct answer must be a valid 1-based option number.")

        self.questions.append({
            "question": question_text,
            "options": options,
            "correct_answer": correct_answer
        })

    def to_dict(self):
        return {
            "id": self.quiz_id,
            "title": self.title,
            "questions": self.questions
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            questions=data.get("questions", []),
            quiz_id=data.get("id")
        )


class QuizManager:
    """Loads, stores, searches, and creates quizzes."""

    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.quizzes = {}
        self.load_quizzes()

    def load_quizzes(self):
        records = load_json(self.file_path, [])
        if not isinstance(records, list):
            raise ValueError("Quiz data must be a JSON list.")
        self.quizzes = {}
        for record in records:
            quiz = Quiz.from_dict(record)
            self.quizzes[quiz.title.casefold()] = quiz

    def save_quizzes(self):
        save_json(self.file_path, [quiz.to_dict() for quiz in self.quizzes.values()])

    def create_quiz(self, title):
        title = title.strip()
        if not title:
            raise ValueError("Quiz title cannot be empty.")
        key = title.casefold()
        if key in self.quizzes:
            raise ValueError("A quiz with this title already exists.")
        quiz = Quiz(title, quiz_id=len(self.quizzes) + 1)
        self.quizzes[key] = quiz
        self.save_quizzes()
        return quiz

    def get_all_quizzes(self):
        return list(self.quizzes.values())

    def search_quizzes(self, search_term):
        term = search_term.strip().casefold()
        if not term:
            return []
        return [quiz for quiz in self.quizzes.values()
                if term in quiz.title.casefold()
                or any(term in q["question"].casefold() for q in quiz.questions)]

    def get_quiz(self, title):
        return self.quizzes.get(title.strip().casefold())
