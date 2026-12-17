class Person:
    """Base class for anyone with a name and an email."""

    def __init__(self, name, email=""):
        self.name = name    # these lines use the setters below
        self.email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if value and "@" not in value:
            raise ValueError("Email must contain '@'.")
        self._email = value.strip()
