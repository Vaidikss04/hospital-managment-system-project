import json

def save_data(data):
    with open("data/patients.json", "w") as f:
        json.dump(data, f)

def load_data():
    try:
        with open("data/patients.json", "r") as f:
            return json.load(f)
    except:
        return []