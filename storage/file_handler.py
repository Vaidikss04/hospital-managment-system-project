import json
import os

FILE_PATH = "data/patients.json"
BILL_FILE = "data/billing.json"


# ---------------- PATIENT DATA ----------------
def save_data(patients):
    data = []

    for p in patients:
        data.append({
            "pid": p.pid,
            "name": p.name,
            "age": p.age,
            "gender": p.gender
        })

    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)


def load_data():
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as f:
        return json.load(f)


# ---------------- BILL DATA ----------------
def save_bill(bill):
    if not os.path.exists(BILL_FILE):
        data = []
    else:
        with open(BILL_FILE, "r") as f:
            try:
                data = json.load(f)
            except:
                data = []

    data.append({
        "patient_id": bill.patient_id,
        "amount": bill.amount
    })

    with open(BILL_FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_bills():
    if not os.path.exists(BILL_FILE):
        return []

    with open(BILL_FILE, "r") as f:
        return json.load(f)