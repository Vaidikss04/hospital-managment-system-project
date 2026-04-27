patients = []

def add_patient():
    pid = input("ID: ")
    name = input("Name: ")

    patients.append({"id": pid, "name": name})

def show_all():
    for p in patients:
        print(p)

def search():
    pid = input("Enter ID to search: ")
    for p in patients:
        if p["id"] == pid:
            print("Found:", p)
            return
    print("Not found")

while True:
    print("\n1.Add 2.Show 3.Search 4.Exit")
    choice = input("Choice: ")

    if choice == "1":
        add_patient()
    elif choice == "2":
        show_all()
    elif choice == "3":
        search()
    elif choice == "4":
        break