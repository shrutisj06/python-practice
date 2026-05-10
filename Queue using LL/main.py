class Node:
    def __init__(self,item=None,next=None):
        self.item=item
        self.next=next
class Queue():
    def __init__(self):
        self.front=None
        self.rear=None
        self.count=0

    def is_empty(self):
        return self.front==None
    def enqueue(self,data):

        n = Node(data)
        if self.is_empty():
         self.rear=n
         self.front=n
        else:
            self.rear.next=n
        self.rear=n
        self.count+=1
    def dequeue(self):
        if self.is_empty():
            raise IndexError("queue is empty")
        elif self.front==self.rear:
            self.front=None
            self.rear=None
        else:
           self.front=self.front.next
        self.count-=1
    def get_front(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        else:
            return self.front.item
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        else:
            return self.rear.item
    def size(self):
        return self.count
q1=Queue()
q1.enqueue(90)
q1.enqueue(50)
q1.enqueue(60)
q1.enqueue(100)
print("the front element is:",q1.get_front())
print("the rear element is:",q1.get_rear())

print("the sizze of queue is",q1.size())

