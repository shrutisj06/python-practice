class Node:
    def __init__(self,item=None ,next=None):
        self.item=item
        self.next=next
class Stack:
    def __init__(self):
        self.top=None
        self.item_count=0
    def is_empty(self):
        return self.top==None
    def push(self,data):
        n=Node(data,self.top)
        self.data=data
        self.top=n
        self.item_count+=1
    def pop(self):
        if not self.is_empty():
            data=self.top.item
            self.top=self.top.next
            self.item_count -= 1
            return data
        else:
            raise IndexError("Stack underflow")
    def peek(self):
        if not self.is_empty():
            return self.top.item
        else:
            raise IndexError("Stack underflow")
    def size(self):
        return self.item_count

s1=Stack()
s1.push(20)
s1.push(80)
s1.push(90)
print("total elements in stack",s1.size())
print("top element on the stack is",s1.peek())
print("popped element is",s1.pop())
print("total elements in stack",s1.size())
