class Node:
    def __init__(self,item=None,priority=None,next=None):
        self.item=item
        self.priority=priority
        self.next=next
class Priority_Queue:
    def __init__(self):
        self.start=None
        self.item_count=0
    def push(self,data,priority):
        n=Node(data,priority)
        if not self.start or priority<self.start.priority:
            n.next=self.start
            self.start=n
        else:
            temp=self.start
            while temp.next and temp.next.priority<=priority:
                temp=temp.next
            n.nxt=temp.next
            temp.next=n
        self.item_count+=1
    def is_empty(self):
        return self.start==None
    def pop(self):
        if self.is_empty():
            raise IndexError
        else:
            data=self.start.item
            self.start=self.start.next
            self.item_count-=1
            return data
    def size(self):
        return self.item_count

p=Priority_Queue()
p.push("shruti",1)
p.push(19,3)
p.push("student",2)
p.push("ece",3)

print("the item popped is:",p.pop())
p.push("4th sem",4)
print("the size of list is",p.size())




