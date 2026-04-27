class Billing:
    def __init__(self, patient_id, amount):
        self.patient_id = patient_id
        self.amount = amount

    def generate_bill(self):
        print(f"Bill for {self.patient_id}: ₹{self.amount}")    