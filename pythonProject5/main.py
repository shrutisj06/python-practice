class Student: #class defined
    def __init__(self, name, english, hindi, maths): #constructor
        self.name = name         #these are the variable instances which are equal
        self.marks1 = english    #to the parameters passed
        self.marks2 = hindi      #so we can access it easily
        self.marks3 = maths
        print("We will calculate your average marks:")

    def avg(self):  #method
        total_marks = self.marks1 + self.marks2 + self.marks3
        average_score = total_marks / 3
        print(f"{self.name}, your average score is: {average_score}")

# Creating instances of the Student class
s1 = Student("Shruti", 87, 89, 90)
s2 = Student("Dimple", 89, 67, 45)

# Calculating and displaying average scores
s1.avg()
s2.avg()



