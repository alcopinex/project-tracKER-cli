# Project Tracker CLI

A command-line tool to manage users, projects and tasks. Needs Python 3.10+.

## Setup
    git clone https://github.com/alcopinex/project-tracker-cli.git
    cd project-tracker-cli
    pipenv install --dev
    pipenv shell

Without pipenv: `pip install -r requirements.txt`

## Usage
    python main.py add-user --name "Alex" --email alex@example.com
    python main.py add-project --user "Alex" --title "CLI Tool" --due-date "2027-01-15"
    python main.py add-task --project "CLI Tool" --title "Implement add-task" --assign "Alex"
    python main.py add-contributor --project "CLI Tool" --title "Implement add-task" --user "Alex"
    python main.py edit-task --project "CLI Tool" --title "Implement add-task" --status in-progress
    python main.py complete-task --project "CLI Tool" --title "Implement add-task"
    python main.py edit-project --project "CLI Tool" --description "Summative lab"
    python main.py list-users
    python main.py list-projects --user "Alex" --search cli
    python main.py list-tasks --project "CLI Tool"

Run `python main.py -h`, or add `-h` after any command, for help.

## Structure
- `main.py`: CLI commands (argparse)
- `models/`: `Person`, `User`, `Project`, `Task`
- `utils/`: JSON storage and helper functions
- `data/`: `tracker.json` (sample data) and `app.log` (created when you run it)
- `tests/`: pytest tests

## Relationships
- One user has many projects; one project has many tasks.
- Users and tasks are many-to-many through each task's `contributors` list.

## Testing and debugging
    pytest
Check `data/app.log`, or run `python -m pdb main.py list-users` to step through the code.

## Known limits
- People are linked to tasks by name.
- There is no login, and two people should not save at the same moment.
