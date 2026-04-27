from models.patient import Patient
from models.billing import Billing
from storage.file_handler import save_data, load_data, save_bill, load_bills
from analytics.billing_analysis import analyze_billing
from visualization.charts import show_chart

patients = []

def add_patient():
    pid = input("Enter Patient ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")

    p = Patient(pid, name, age, gender)
    patients.append(p)

    save_data(patients)   # 🔥 THIS LINE IS IMPORTANT

def generate_bill():
    pid = input("Enter Patient ID: ")

    for p in patients:
        if p.pid == pid:
            amount = float(input("Enter Amount: "))
            bill = Billing(pid, amount)

            bill.generate_bill()
            save_bill(bill)   # 🔥 save bill

            return

    print("Patient not found ❌")

while True:
    print("\n1.Add Patient 2.Bill 3.Show Patients 4.Analysis 5.Chart 6.Exit")
    ch = input("Choice: ")

    if ch == "1":
        add_patient()
    elif ch == "2":
        generate_bill()
    elif ch == "3":
        for p in patients:
            p.display()
    elif ch == "4":
        analyze_billing()
    elif ch == "5":
        show_chart()
    elif ch == "6":
        break

patients = []

loaded_data = load_data()

for p in loaded_data:
    patient = Patient(p["pid"], p["name"], p["age"], p["gender"])
    patients.append(patient)