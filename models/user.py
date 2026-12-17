from models.person import Person
from models.project import Project


class User(Person):
    """A user IS a Person, and HAS many projects."""

    next_id = 1  # class attribute: shared by all users

    def __init__(self, name, email="", user_id=None):
        super().__init__(name, email)
        self.id = user_id or User.next_id
        User.next_id = max(User.next_id, self.id + 1)
        self.projects = []

    def __str__(self):
        return f"{self.name} (ID {self.id})"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [project.to_dict() for project in self.projects],
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"], data["email"], data["id"])
        user.projects = [Project.from_dict(p) for p in data["projects"]]
        return user
