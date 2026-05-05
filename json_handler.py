import json
from datetime import datetime


FILE_NAME = "results.json"


def read_results():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        return []


def save_result(name, wpm, accuracy):
    results = read_results()

    new_result = {
        "name": name,
        "wpm": wpm,
        "accuracy": accuracy,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    results.append(new_result)

    with open(FILE_NAME, "w") as file:
        json.dump(results, file, indent=4)

    print("Result saved successfully")