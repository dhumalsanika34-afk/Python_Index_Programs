from datetime import date

class Person:

    def __init__(self, name, country, dob):
        self.name = name
        self.country = country
        self.dob = dob

    def calculate_age(self):
        today = date.today()

        age = today.year - self.dob.year

        if (today.month, today.day) < (self.dob.month, self.dob.day):
            age = age - 1

        return age


name = input("Enter name: ")
country = input("Enter country: ")

dob_input = input("Enter date of birth (YYYY-MM-DD): ")
dob = date.fromisoformat(dob_input)

p = Person(name, country, dob)

print("Name:", p.name)
print("Country:", p.country)
print("Age:", p.calculate_age())