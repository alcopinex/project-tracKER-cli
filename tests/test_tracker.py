import pytest

from main import main
from models import Person, Task, User
from utils.helpers import format_date
from utils.storage import load_users


@pytest.fixture
def data(tmp_path):
    """A temporary data file, so tests never touch your real data."""
    path = str(tmp_path / "test.json")
    main(["add-user", "--name", "Alex"], path)
    main(["add-project", "--user", "Alex", "--title", "CLI Tool"], path)
    main(["add-task", "--project", "CLI Tool", "--title", "Write code"], path)
    return path


def test_user_inherits_person():
    assert isinstance(User("Sam"), Person)


def test_bad_values_are_rejected():
    with pytest.raises(ValueError):
        User("Sam", "not-an-email")
    with pytest.raises(ValueError):
        Task("Test", status="done-ish")


def test_format_date():
    assert format_date("5 Jan 2027") == "2027-01-05"
    with pytest.raises(ValueError):
        format_date("banana")


def test_complete_task_is_saved(data):
    assert main(["complete-task", "--project", "CLI Tool", "--title", "Write code"], data) == 0
    assert load_users(data)[0].projects[0].tasks[0].status == "complete"


def test_contributor_and_edit(data):
    main(["add-contributor", "--project", "CLI Tool", "--title", "Write code", "--user", "Alex"], data)
    main(["edit-project", "--project", "CLI Tool", "--title", "Tracker"], data)
    project = load_users(data)[0].projects[0]
    assert project.title == "Tracker"
    assert project.tasks[0].contributors == ["Alex"]


def test_list_and_search(data, capsys):
    assert main(["list-projects", "--user", "Alex", "--search", "cli"], data) == 0
    assert "CLI Tool" in capsys.readouterr().out


def test_unknown_user_gives_error(data):
    assert main(["add-project", "--user", "Nobody", "--title", "X"], data) == 1


def test_damaged_file_is_not_overwritten(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{broken")
    assert main(["add-user", "--name", "Sam"], str(path)) == 1
    assert path.read_text() == "{broken"
