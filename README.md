# Student Study Planner 📚

A local-first academic productivity dashboard built with **Python, Streamlit, SQLite and Pandas**. Organise assignments, plan weekly deadlines, and track your study time.

## Features
- Task management with subject, due date, priority, estimated duration and notes.
- Mark tasks complete and filter by status or subject.
- Log study sessions and review your study history.
- Dashboard with completion, pending work, overdue items and study time.
- Weekly deadline planner.
- Export study-session history as CSV.
- Local SQLite storage; no account or external API required.

## Getting started

Clone the repository:

    git clone https://github.com/VeerPol/student-study-planner.git
    cd student-study-planner

Create a virtual environment (recommended):

    python -m venv .venv
    .venv\\Scripts\\Activate.ps1

On macOS/Linux, activate with source .venv/bin/activate.

Install dependencies:

    pip install -r requirements.txt

Run the app:

    streamlit run app.py

The SQLite database is created automatically on first launch.

## Project structure

    student-study-planner/
    ├── .github/workflows/ci.yml
    ├── .streamlit/config.toml
    ├── app.py
    ├── requirements.txt
    ├── .gitignore
    ├── LICENSE
    └── README.md

## Tech stack
| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Interactive interface |
| SQLite | Local persistent storage |
| Pandas | Study history and analytics |
| GitHub Actions | Python syntax check |

## Privacy
Tasks and sessions are stored in the local study_planner.db file. The database is excluded from Git by .gitignore. No cloud account is needed.

## Roadmap
- Calendar view and recurring study goals
- Subject-specific target hours
- Pomodoro focus timer
- Edit tasks and delete study sessions
- Optional cloud sync and authentication

## License
MIT. See LICENSE.
