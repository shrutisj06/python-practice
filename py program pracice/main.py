str=input("enter the string")
l=len(str)
k=0
x=1
for i in range(l):
    if str[i]==str[l-x]:
        k=0
        x=+1
    else:
        k=1
if (k==0):
    print("str is  a palindrome")
else:
    print("str is not a palindrome")

