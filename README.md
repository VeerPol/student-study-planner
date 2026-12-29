# Student Study Planner 📚

A local-first academic productivity dashboard built with **Python, Streamlit, SQLite and Pandas**. It helps students organise assignments, plan weekly deadlines, record focused study sessions, and understand their academic workload from one simple workspace.

## About the project

Student Study Planner is designed to make day-to-day academic planning easier. Instead of keeping assignments, due dates, and study logs in separate places, students can manage them in one dashboard. Add tasks with a subject, deadline, priority, and estimated duration; mark work complete as you progress; and record study sessions to see where your time goes.

The application runs locally on your computer and stores information in an SQLite database. It does not require an account, paid service, or external API. It is suitable as a student productivity project and can be extended with features such as a Pomodoro timer, recurring goals, and calendar integration.

## Screenshots

These are **illustrative interface previews** of the app's main screens (not live application captures).

### Dashboard
![Student Study Planner dashboard preview](assets/screenshots/dashboard.svg)

### Task management
![Student Study Planner task management preview](assets/screenshots/tasks.svg)

### Weekly planner
![Student Study Planner weekly plan preview](assets/screenshots/weekly-plan.svg)

## Features

- Dashboard showing total, completed, pending, and overdue tasks.
- Progress indicator and upcoming assignment deadlines.
- Create tasks with subject, due date, priority, estimated duration, and notes.
- Mark tasks complete and filter tasks by status or subject.
- Log study sessions with date, subject, duration, and notes.
- Review weekly study time and subject-wise study activity.
- Weekly deadline planner.
- Export study-session history as CSV.
- Local SQLite storage; no account or external API required.

## Getting started

Clone the repository:

    git clone https://github.com/VeerPol/student-study-planner.git
    cd student-study-planner

Create a virtual environment (recommended):

    python -m venv .venv
    .venv\Scripts\Activate.ps1

On macOS/Linux, activate with:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Run the app:

    streamlit run app.py

The SQLite database is created automatically on first launch.

## Project structure

    student-study-planner/
    ├── .github/workflows/ci.yml
    ├── .streamlit/config.toml
    ├── assets/
    │   └── screenshots/
    │       ├── dashboard.svg
    │       ├── tasks.svg
    │       └── weekly-plan.svg
    ├── app.py
    ├── requirements.txt
    ├── .gitignore
    ├── LICENSE
    └── README.md

## Tech stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Interactive web interface |
| SQLite | Local persistent storage |
| Pandas | Study history and analytics |
| GitHub Actions | Python syntax check |

## Privacy

Tasks and study sessions are stored in the local `study_planner.db` file on the device running the app. The database is excluded from Git by `.gitignore`. No cloud account is needed. Back up this database file if you want to preserve your planner data.

## Roadmap

- Calendar view and recurring study goals
- Subject-specific target hours
- Pomodoro focus timer
- Edit tasks and delete study sessions
- Optional cloud sync and authentication

## License

MIT. See [LICENSE](LICENSE).
