class Billing:
    def __init__(self, patient_id, amount):
        self.patient_id = patient_id
        self.amount = amount

    def generate_bill(self):
        print(f"\n--- BILL RECEIPT ---")
        print(f"Patient ID: {self.patient_id}")
        print(f"Amount: ₹{self.amount}")