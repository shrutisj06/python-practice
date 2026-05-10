"""class fruits:
    __fruitname="apple" #we created a private attribrute with__

    def __hello(self):
        print("hello world")

f1=fruits()
print(f1.__hello())    #private method"""

class subjects:
    @staticmethod
    def semester1():
        print("there are 7 subjects in this semester")
class name(subjects):
    def __init__(self,name,credit):
        self.name=name
        self.credit=credit
s1=name("physics",3)
s2=name("chemistry",3)
s1.semester1()
print ("name of the subject is:",s1.name)
print ("the credit of this subject is",s2.credit)




