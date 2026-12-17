"""Saving and loading data as JSON."""
import json
import os

from models import User


def load_users(path):
    try:
        with open(path) as file:
            return [User.from_dict(item) for item in json.load(file)]
    except FileNotFoundError:
        return []  # first run: nothing saved yet
    except (json.JSONDecodeError, KeyError, TypeError) as error:
        # Stop here, so we never overwrite a damaged file with empty data
        raise ValueError(f"Data file '{path}' is damaged: {error}")


def save_users(users, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    temp = f"{path}.tmp"
    with open(temp, "w") as file:
        json.dump([user.to_dict() for user in users], file, indent=2)
    os.replace(temp, path)  # swap in the new file only once fully written
