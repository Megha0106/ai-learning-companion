import json
import os

FILE_PATH = "progress.json"


def load_progress():
    if not os.path.exists(FILE_PATH):
        return {}

    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_progress(data):
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=2)


def update_progress(topic, status):
    data = load_progress()
    data[topic] = status
    save_progress(data)
    return data


def get_progress():
    return load_progress()