class Deque:
    def __init__(self):
        self.items=[]
    def is_empty(self):
       return len(self.items)==0
    def insert_front(self,data):
        self.items.insert(0,data)
    def insert_rear(self,data):
        self.items.append(data)
    def delete_front(self):
        if self.is_empty():
            raise IndexError("deque is empty")
        else:
            self.items.pop(0)
    def delete_rear(self):
        if self.is_empty():
            raise IndexError("deque is empty")
        else:
            self.items.pop()
    def get_front(self):
        if self.is_empty():
            raise IndexError("deque is empty")
        else:
            return self.items[0]
    def get_rear(self):
        return self.items[-1]
    def size(self):
        return len(self.items)
d1=Deque()
d1.insert_front(90)
d1.insert_rear(20)
d1.insert_front(70)
d1.insert_rear(60)
print("the size of list is:",d1.size())
d1.delete_rear()
print("the size of list is:",d1.size())
print("the front element is:",d1.get_front())
print("the last element is:",d1.get_rear())
d1.delete_front()
print("the size of list is:",d1.size())







