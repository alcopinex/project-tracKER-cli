"""Small reusable functions."""
from dateutil import parser as date_parser
from rich.console import Console
from rich.table import Table

console = Console()


def format_date(text):
    """Turn '5 Jan 2027' or '2027-01-05' into '2027-01-05'."""
    if not text:
        return ""
    try:
        return date_parser.parse(text).date().isoformat()
    except (ValueError, OverflowError):
        raise ValueError(f"Invalid date: '{text}'")


def show_table(title, columns, rows):
    table = Table(title=title)
    for column in columns:
        table.add_column(column)
    for row in rows:
        table.add_row(*[str(cell) for cell in row])
    console.print(table)


def find_user(users, name):
    for user in users:
        if user.name.lower() == name.lower():
            return user
    raise ValueError(f"User '{name}' not found.")


def all_projects(users):
    return [project for user in users for project in user.projects]


def find_project(users, title):
    for project in all_projects(users):
        if project.title.lower() == title.lower():
            return project
    raise ValueError(f"Project '{title}' not found.")


def find_task(project, title):
    for task in project.tasks:
        if task.title.lower() == title.lower():
            return task
    raise ValueError(f"Task '{title}' not found in '{project.title}'.")
