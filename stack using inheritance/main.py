class Stack(list):
    def is_empty(self):
        return len(self)==0
    def push(self,data):
        self.append(data)
    def pop(self):
        #self.pop() we can't write this way same prototype in parent and child class
        #overriding
        if not self.is_empty():
            return super().pop()
        else:
            raise IndexError("Stack is empty")
    def peek(self):
        if not self.is_empty():
            return self[-1]
        else:
            raise IndexError("Stack is empty")
    def size(self):
        return len(self)

    def insert(self,index,data):
        raise AttributeError("no attribute insertion allowed ")

s1=Stack()
s1.push(10)
s1.push(90)
s1.push(30)
print("top value=",s1.peek())




