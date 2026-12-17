"""Project Tracker CLI - entry point."""
import argparse
import logging
import os

from models import Project, Task, User
from utils.helpers import (all_projects, console, find_project, find_task,
                           find_user, format_date, show_table)
from utils.storage import load_users, save_users

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "tracker.json")


# Commands 
def add_user(users, args):
    if any(u.name.lower() == args.name.strip().lower() for u in users):
        raise ValueError("That user already exists.")
    user = User(args.name, args.email)
    users.append(user)
    console.print(f"Added user: {user}")


def list_users(users, args):
    rows = [[u.id, u.name, u.email, len(u.projects)] for u in users]
    show_table("Users", ["ID", "Name", "Email", "Projects"], rows)


def add_project(users, args):
    user = find_user(users, args.user)
    if any(p.title.lower() == args.title.strip().lower() for p in all_projects(users)):
        raise ValueError("A project with that title already exists.")
    project = Project(args.title, args.description, format_date(args.due_date))
    user.projects.append(project)
    console.print(f"Added project: {project} for {user.name}")


def list_projects(users, args):
    owners = [find_user(users, args.user)] if args.user else users
    search = (args.search or "").lower()
    rows = [[p.id, p.title, u.name, p.description, p.due_date]
            for u in owners for p in u.projects if search in p.title.lower()]
    show_table("Projects", ["ID", "Title", "Owner", "Description", "Due"], rows)


def edit_project(users, args):
    project = find_project(users, args.project)
    if args.title:
        others = [p for p in all_projects(users) if p is not project]
        if any(p.title.lower() == args.title.strip().lower() for p in others):
            raise ValueError("A project with that title already exists.")
        project.title = args.title
    if args.description:
        project.description = args.description
    if args.due_date:
        project.due_date = format_date(args.due_date)
    console.print(f"Updated project: {project}")


def add_task(users, args):
    project = find_project(users, args.project)
    if any(t.title.lower() == args.title.strip().lower() for t in project.tasks):
        raise ValueError("That task already exists in this project.")
    assignee = find_user(users, args.assign).name if args.assign else ""
    task = Task(args.title, assignee)
    project.tasks.append(task)
    console.print(f"Added task: {task}")


def list_tasks(users, args):
    project = find_project(users, args.project)
    rows = [[t.id, t.title, t.status, t.assigned_to, ", ".join(t.contributors)]
            for t in project.tasks]
    show_table(f"Tasks: {project.title}",
               ["ID", "Title", "Status", "Assigned", "Contributors"], rows)


def edit_task(users, args):
    task = find_task(find_project(users, args.project), args.title)
    if args.status:
        task.status = args.status
    if args.assign:
        task.assigned_to = find_user(users, args.assign).name
    console.print(f"Updated task: {task}")


def complete_task(users, args):
    task = find_task(find_project(users, args.project), args.title)
    task.complete()
    console.print(f"Completed: {task}")


def add_contributor(users, args):
    task = find_task(find_project(users, args.project), args.title)
    user = find_user(users, args.user)
    task.add_contributor(user.name)
    console.print(f"{user.name} is now a contributor on '{task.title}'")


#Command-line setup 
def build_parser():
    parser = argparse.ArgumentParser(description="Project Tracker CLI")
    commands = parser.add_subparsers(dest="command", required=True)

    def command(name, function, help_text, required=(), optional=()):
        sub = commands.add_parser(name, help=help_text)
        for option in required:
            sub.add_argument(f"--{option}", required=True)
        for option in optional:
            sub.add_argument(f"--{option}", default="")
        sub.set_defaults(function=function)

    command("add-user", add_user, "Create a user", ["name"], ["email"])
    command("list-users", list_users, "Show all users")
    command("add-project", add_project, "Add a project to a user",
            ["user", "title"], ["description", "due-date"])
    command("list-projects", list_projects, "Show or search projects",
            optional=["user", "search"])
    command("edit-project", edit_project, "Change a project",
            ["project"], ["title", "description", "due-date"])
    command("add-task", add_task, "Add a task to a project",
            ["project", "title"], ["assign"])
    command("list-tasks", list_tasks, "Show a project's tasks", ["project"])
    command("edit-task", edit_task, "Change status or assignee",
            ["project", "title"], ["status", "assign"])
    command("complete-task", complete_task, "Mark a task complete", ["project", "title"])
    command("add-contributor", add_contributor, "Add a helper to a task",
            ["project", "title", "user"])
    return parser


def main(argv=None, data_file=DATA_FILE):
    args = build_parser().parse_args(argv)
    try:
        users = load_users(data_file)
        args.function(users, args)
        if not args.command.startswith("list-"):
            save_users(users, data_file)
        logging.info("Ran %s", args.command)
        return 0
    except (ValueError, OSError) as error:
        logging.error("%s failed: %s", args.command, error)
        console.print(f"Error: {error}", style="red", markup=False)
        return 1


if __name__ == "__main__":
    logging.basicConfig(filename=os.path.join(os.path.dirname(DATA_FILE), "app.log"),
                        level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    raise SystemExit(main())
