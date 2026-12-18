# Quiz Application (Python Console Project)

A console-based multiple-choice quiz application implemented according to the supplied
**Quiz Application PRD v1.0**.

## Features

- Create quizzes with multiple-choice questions and numbered options.
- Validate question text, options, and correct option numbers.
- Take quizzes and calculate scores.
- View all quizzes.
- Search quizzes by title or question keyword.
- Store quizzes and user scores in local JSON files.
- Handle invalid input, missing files, and invalid JSON data.
- Unit tests using Python's built-in `unittest` framework.

## Technology

- Python 3.x
- Built-in data structures (dictionaries and lists)
- JSON file I/O
- Object-oriented programming (Quiz, QuizManager, User, UserManager)
- `unittest`

No third-party packages are required.

## Project structure

```text
quiz_application_project/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── quiz.py
│   ├── user.py
│   └── utils.py
├── data/
│   ├── quizzes.json
│   └── users.json
├── tests/
│   ├── __init__.py
│   ├── test_quiz.py
│   ├── test_user.py
│   └── test_utils.py
└── README.md
```

## Run the application

Open a terminal in the project root and run:

```bash
python -m src.main
```

On Windows PowerShell, the same command works:

```powershell
python -m src.main
```

## Run tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

## Data files

- `data/quizzes.json`: quiz titles, questions, options, and correct option numbers.
- `data/users.json`: usernames and quiz scores.

The PRD lists `username` and `password_hash` in the User model but explicitly says
authentication is not applicable for this local MVP. Therefore, this implementation
does not ask for or store passwords; `password_hash` remains an empty model field.

## Scope notes

This is intentionally a local, single-process console program. It does not include
a web frontend, API, hosting, login system, real-time collaboration, or advanced
quiz analytics, because those are outside the supplied PRD's MVP scope.
