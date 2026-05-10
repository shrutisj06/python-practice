class Person:
    def __init__(self,name,country,dob):
        self.name=name
        self.country=country
        self.dob=dob
    def calculate_age(self):
        current_year=2024
        age=current_year-self.dob
        if (current_year<self.dob):
            print("invalid input")
        else:
            return age

person1=Person("shruti","India",2004)
print(person1.name)
print(person1.country)
print(person1.calculate_age())