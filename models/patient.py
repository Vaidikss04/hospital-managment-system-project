class Patient:
    def __init__(self, pid, name, age, gender):
        self.pid = pid
        self.name = name
        self.age = age
        self.gender = gender

    def display(self):
        print(f"{self.pid} | {self.name} | {self.age} | {self.gender}")