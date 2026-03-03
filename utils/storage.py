import json
import os

DATA_FILE = "data/storage.json"

def load_data():
    """
    Load JSON data safely.
    """
    if not os.path.exists(DATA_FILE):
        return {"users": [], "projects": [], "tasks": []}

    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"users": [], "projects": [], "tasks": []}

def save_data(data):
    """
    Save dictionary data to JSON.
    """
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)