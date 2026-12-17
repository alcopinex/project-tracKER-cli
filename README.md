# Project Tracker CLI

A simple Python command-line app for managing users, projects and tasks. Data is saved in a JSON file.

## Features
- Add and list users, projects and tasks
- Search and edit projects
- Assign tasks, add contributors and mark tasks complete

## Setup
Needs Python 3.10+.
```bash
python -m pip install pipenv
pipenv install --dev
pipenv shell
```

## Usage
```bash
python main.py add-user --name "Sam" --email sam@example.com
python main.py add-project --user "Sam" --title "Website"
python main.py add-task --project "Website" --title "Design home page" --assign "Sam"
python main.py complete-task --project "Website" --title "Design home page"
python main.py list-tasks --project "Website"
```
Run `python main.py -h` to see all commands.

## Tests
```bash
pytest
```

## Project Structure
- `main.py`: the commands
- `models/`: User, Project and Task classes
- `utils/`: saving, loading and helper functions
- `data/`: saved data
- `tests/`: unit tests

## Author
Maxwell Mogaka
