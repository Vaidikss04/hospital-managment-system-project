wards = {
    "General": [],
    "ICU": [],
    "Private": []
}

def assign_ward(patient):
    ward = input("Enter ward: ")
    if ward in wards:
        wards[ward].append(patient)
    else:
        print("Invalid ward")