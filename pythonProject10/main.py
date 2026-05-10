class Vehicle:
    def __init__(self,type,brand,model) :  #created a class with instance attributes
        self.type=type
        self.brand=brand
        self.model=model

    def xyz(self,abc):
        print("We are defining the road transportation")
        self.abc=abc
class Bus(Vehicle):
    def __init__(self,type,brand,model,ticket_price,capacity,abc):
        self.ticket_price=ticket_price
        self.capacity=capacity
        super().__init__(type,brand,model)
        super().xyz(abc)
obj1=Bus("AC","xyz","2015",500,60,"prq")
print(obj1.ticket_price)
print(obj1.model)
print(obj1.brand)
print(isinstance(obj1,Bus))
print(isinstance(obj1,Vehicle))
print(obj1.abc)
print(type(obj1))


