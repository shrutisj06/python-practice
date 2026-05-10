#to swap first and last element
list1=[4,6,5,7,8]
size=len(list1)
temp=list1[0]
list1[0]=list1[size-1]
list1[size-1]=temp

print(list1)

#max of two elements

a=int (input("enter your first number"))
b=int(input("enter your second number:"))
c=int(input("enter your third number"))
if(a>b and a>c):
    print("a is the largest:",a)
elif(b>c):
    print("b is the largest:",b)
else:
    print("c is the largest",c)

