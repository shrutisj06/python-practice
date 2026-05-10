from abc import ABC,abstractmethod
class Shapes(ABC):
    @abstractmethod
    def area(self,radius):
        pass

class Circle(Shapes):
    def perimeter(self,radius):
        self.radius=radius
        c=int(2*3.14*self.radius)
        return c


    def area(self,radius):
        self.radius=radius
        areaa=int(3.14**self.radius*2)
        return areaa

    import os
    cwd = os.getcwd()
    print("Current working directory:", cwd)

obj1=Circle()
print(obj1.area(4))
print(obj1.perimeter(5))