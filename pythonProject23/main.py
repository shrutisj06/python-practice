class stack:
    def __init__(self):
        self.items=[]
    def is_empty(self):
        return len(self.items)==0
    #here we used len function to check if list length is 0 or not
    #if it is 0 it wil return true else false
    def push(self,data):
        self.data=data
        self.items.append(data)
    #used list method append to post data at the last
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            raise IndexError("stack is empty")
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            raise IndexError("stack is empty")
    def size(self):
        return len(self.items)
s1=stack()
s1.push(10)
s1.push(44)
s1.push(78)
print(s1.peek())
print ("removed element is:",s1.pop())

