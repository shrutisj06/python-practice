class Queue(list):
    def __init__(self):
        self.num_queue=[]
    def is_empty(self):
        return len(self.num_queue)==0
    def enqueue(self,data):
        self.num_queue.append(data)
    def dequeue(self):
        if not self.is_empty():
            return self.num_queue.pop(0)
        else:
            raise IndexError("stack underflow")
    def get_front(self):
        if not self.is_empty():
         return self.num_queue[0]
        else:
            raise IndexError
    def get_rear(self):
        if not self.is_empty():
            return self.num_queue[-1]
        else:
            raise IndexError
    def size(self):
        return len(self.num_queue)

s1=Queue()
(s1.enqueue(50))
(s1.enqueue(60))
(s1.enqueue(70))
(s1.enqueue(80))
print("the value of front is",s1.get_front())
print("the value of rear is",s1.get_rear())
print("the popped element is",s1.dequeue())
print(s1.size())








































