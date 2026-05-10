class Priority_Queue():
    def __init__(self):
       self.items=[]
    def push(self,data,priority):
        index=0
        while index<len(self.items) and self.items[index][1]<=priority:
            index+=1
        self.items.insert(index,(data,priority))
    def is_empty(self):
        return len(self.items)==0
    def pop(self):
        if self.is_empty():
            raise IndexError
        else:
          return  self.items.pop(0)[0]
    def size(self):
        return len(self.items)
p=Priority_Queue()
p.push("shruti",1)
p.push(19,3)
p.push("student",2)
p.push("ece",3)

print("the item popped is:",p.pop())
p.push("4th sem",4)
print("the size of list is",p.size())





