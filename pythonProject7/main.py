class Student:  #name of the class

   def __init__(self,fullname):
       self.fullname=fullname
       print("adding new student")


s1=Student("shruti jain")  #object that belongs to student class
print(s1.fullname)

#all classes have a inbuilt functon called init.
# it is executed everytime at the time of creation of an object.

'''class car:
    color="black"
    brand="mercedes"
car1=car()
print(car1.color)
print(car1.brand)'''