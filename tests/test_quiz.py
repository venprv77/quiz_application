import json
import tempfile
import unittest
from pathlib import Path
from src.quiz import Quiz, QuizManager


class TestQuiz(unittest.TestCase):
    def test_add_question(self):
        quiz = Quiz("Python")
        quiz.add_question("What is Python?", ["Language", "Browser"], 1)
        self.assertEqual(len(quiz.questions), 1)

    def test_invalid_correct_answer(self):
        quiz = Quiz("Python")
        with self.assertRaises(ValueError):
            quiz.add_question("Question?", ["A", "B"], 3)

    def test_empty_question(self):
        quiz = Quiz("Python")
        with self.assertRaises(ValueError):
            quiz.add_question(" ", ["A", "B"], 1)

    def test_duplicate_options(self):
        quiz = Quiz("Python")
        with self.assertRaises(ValueError):
            quiz.add_question("Question?", ["A", "a"], 1)

    def test_create_and_search_quiz(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = QuizManager(Path(folder) / "quizzes.json")
            manager.create_quiz("Python Basics")
            self.assertEqual(len(manager.search_quizzes("python")), 1)
            self.assertEqual(len(manager.get_all_quizzes()), 1)

    def test_duplicate_title_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = QuizManager(Path(folder) / "quizzes.json")
            manager.create_quiz("Python")
            with self.assertRaises(ValueError):
                manager.create_quiz("python")

    def test_quizzes_persist(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "quizzes.json"
            manager = QuizManager(path)
            quiz = manager.create_quiz("Python")
            quiz.add_question("2 + 2?", ["3", "4"], 2)
            manager.save_quizzes()
            loaded = QuizManager(path)
            self.assertEqual(loaded.get_quiz("Python").questions[0]["correct_answer"], 2)


if __name__ == "__main__":
    unittest.main()
