def add_patient():
    patient_id = input("Enter Patient ID: ")

    name = input("Enter Name: ")
    if name == "":
        print("Name cannot be empty")
        return

    age = int(input("Enter Age: "))
    if age <= 0:
        print("Invalid Age")
        return

    gender = input("Enter Gender (M/F): ")
    if gender not in ["M", "F"]:
        print("Invalid Gender")
        return

    print("\nValid Patient Added!")