class Node:
    def __init__(self,item=None,prev=None,next=None):
        self.prev=prev
        self.item=item
        self.next=next
class Deque:
    def __init__(self):
        self.front=None
        self.rear=None
        self.item_count=0
    def is_empty(self):
        return self.item_count==0
    def insert_front(self,data):
        n=Node(data,None,self.front)
        if self.is_empty():

            self.rear=n
        else:
            self.front.prev=n
        self.front = n
        self.item_count+=1

    def inset_rear(self,data):
        n=Node(data,self.rear,None)
        if self.is_empty():
            self.front=n
        else:
            self.rear.next=n
        self.item_count += 1
        self.rear=n
    def delete_front(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        elif self.front==self.rear:
            self.front=None
            self.rear=None
        else:
            self.front=self.front.next
            self.front.prev=None
        self.item_count-=1
    def delete_rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        elif self.front == self.rear:
            self.front = None
            self.rear = None
        else:
            self.rear=self.rear.prev
            self.rear.next=None
        self.item_count-=1
    def get_front(self):
        if self.is_empty():
            raise IndexError("empty")
        else:
            return self.front.item
    def get_rear(self):
        if self.is_empty():
             raise IndexError("empty")
        else:
             return self.rear.item
    def size(self):
        return self.item_count

d1=Deque()
d1.insert_front(1)
d1.inset_rear(11)
d1.insert_front(2)
d1.inset_rear(22)
d1.insert_front(3)
print("the size is",d1.size())
print("the front element is:",d1.get_front())
print("the last element is:",d1.get_rear())
d1.delete_front()
print("the front element is:",d1.get_front())
d1.delete_rear()
print("the last element is:",d1.get_rear())
print("the size is",d1.size())









