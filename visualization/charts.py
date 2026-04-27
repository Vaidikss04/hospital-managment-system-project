import pandas as pd
import matplotlib.pyplot as plt

def show_chart():
    try:
        df = pd.read_json("data/billing.json")
    except:
        print("No data to plot ")
        return

    grouped = df.groupby("patient_id")["amount"].sum()

    grouped.plot(kind="bar")

    plt.title("Total Billing per Patient")
    plt.xlabel("Patient ID")
    plt.ylabel("Total Amount")

    plt.show()