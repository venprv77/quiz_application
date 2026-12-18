"""User model and score persistence.

The PRD lists username and password_hash as User attributes, but authentication
is explicitly out of scope. password_hash is therefore kept empty by default;
this project does not collect or verify passwords.
"""
from pathlib import Path
from .utils import load_json, save_json


class User:
    def __init__(self, username, password_hash="", scores=None):
        self.username = username.strip()
        self.password_hash = password_hash
        self.scores = scores if scores is not None else []

    def add_score(self, quiz_title, score, total):
        self.scores.append({
            "quiz_title": quiz_title,
            "score": score,
            "total": total
        })

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "scores": self.scores
        }


class UserManager:
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.users = {}
        self.load_users()

    def load_users(self):
        records = load_json(self.file_path, [])
        if not isinstance(records, list):
            raise ValueError("User data must be a JSON list.")
        self.users = {
            record["username"].casefold(): User(
                record["username"],
                record.get("password_hash", ""),
                record.get("scores", [])
            )
            for record in records
        }

    def get_or_create_user(self, username):
        username = username.strip()
        if not username:
            raise ValueError("Username cannot be empty.")
        key = username.casefold()
        if key not in self.users:
            self.users[key] = User(username)
            self.save_users()
        return self.users[key]

    def save_users(self):
        save_json(self.file_path, [user.to_dict() for user in self.users.values()])

    def record_score(self, username, quiz_title, score, total):
        user = self.get_or_create_user(username)
        user.add_score(quiz_title, score, total)
        self.save_users()
        return user
