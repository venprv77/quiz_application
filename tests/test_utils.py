import json
import tempfile
import unittest
from pathlib import Path
from src.utils import load_json, save_json


class TestUtils(unittest.TestCase):
    def test_save_and_load_json(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.json"
            expected = [{"name": "Quiz"}]
            save_json(path, expected)
            self.assertEqual(load_json(path, []), expected)

    def test_missing_file_returns_default(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(load_json(Path(folder) / "missing.json", []), [])


if __name__ == "__main__":
    unittest.main()
