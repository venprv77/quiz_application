import tempfile
import unittest
from pathlib import Path
from src.user import User, UserManager


class TestUser(unittest.TestCase):
    def test_add_score(self):
        user = User("Ravi")
        user.add_score("Python", 4, 5)
        self.assertEqual(user.scores[0]["score"], 4)

    def test_record_and_reload_score(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "users.json"
            manager = UserManager(path)
            manager.record_score("Ravi", "Python", 3, 5)
            loaded = UserManager(path)
            self.assertEqual(loaded.users["ravi"].scores[0]["total"], 5)

    def test_empty_username_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = UserManager(Path(folder) / "users.json")
            with self.assertRaises(ValueError):
                manager.get_or_create_user(" ")


if __name__ == "__main__":
    unittest.main()
