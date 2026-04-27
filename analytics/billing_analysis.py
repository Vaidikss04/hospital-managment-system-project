import pandas as pd

def analyze_billing():
    try:
        df = pd.read_json("data/billing.json")
    except:
        print("No billing data found ❌")
        return

    print("\n--- BILLING ANALYSIS ---")

    total = df["amount"].sum()
    avg = df["amount"].mean()

    print(f"Total Revenue: ₹{total}")
    print(f"Average Bill: ₹{avg}")

    print("\nAll Records:")
    print(df)
