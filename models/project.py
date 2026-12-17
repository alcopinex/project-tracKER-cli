from models.task import Task


class Project:
    """A project HAS many tasks."""

    next_id = 1

    def __init__(self, title, description="", due_date="", project_id=None):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.id = project_id or Project.next_id
        Project.next_id = max(Project.next_id, self.id + 1)
        self.tasks = []

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value.strip():
            raise ValueError("Title cannot be empty.")
        self._title = value.strip()

    def __str__(self):
        return f"{self.title} (ID {self.id})"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [task.to_dict() for task in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(data["title"], data["description"], data["due_date"], data["id"])
        project.tasks = [Task.from_dict(t) for t in data["tasks"]]
        return project
