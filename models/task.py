class Task:
    """A task can have many contributors, and a user can help on many tasks."""

    next_id = 1
    STATUSES = ["pending", "in-progress", "complete"]

    def __init__(self, title, assigned_to="", status="pending",
                 contributors=None, task_id=None):
        self.title = title
        self.assigned_to = assigned_to
        self.status = status
        self.contributors = contributors or []
        self.id = task_id or Task.next_id
        Task.next_id = max(Task.next_id, self.id + 1)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value.strip():
            raise ValueError("Title cannot be empty.")
        self._title = value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(self.STATUSES)}")
        self._status = value

    def complete(self):
        self.status = "complete"

    def add_contributor(self, name):
        if name not in self.contributors:
            self.contributors.append(name)

    def __str__(self):
        return f"{self.title} (ID {self.id}) - {self.status}"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status,
            "contributors": self.contributors,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["assigned_to"], data["status"],
                   data["contributors"], data["id"])
