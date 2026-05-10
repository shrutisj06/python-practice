#method overriding
class Name:
    def first_name(self):
        print("kindly write your irst name")
class New_name(Name):
    def first_name(self):
        print("i am modified version oof name")
    def last_name(self):
        print("kindly write your last name")

obj1=New_name()
print(obj1.first_name())
print(obj1.last_name())
