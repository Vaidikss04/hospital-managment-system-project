def add_patient():
    patient_id = input("Enter Patient ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")

    print("\n--- Patient Details ---")
    print(f"ID: {patient_id}")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Gender: {gender}")

add_patient()   