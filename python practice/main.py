'''a=int(input("enter first number"))
b=int(input("enter second number"))
if(a>b):
    temp=b
else:
    temp=a
for i in range(1,temp+1):
    if(a%i==0 & b%i==0):
        gcd=i
print("gcd of two numbers is",gcd)'''

'''def gcd(a,b):
    if a==0:
        return b
    else:
        return gcd(b%a,a)


a = int(input("enter the value of a:"))
b = int(input("enter the value of b:"))
print("gcd of a and b is:",gcd(a,b))'''

'''a = int(input("enter the value of a:"))
b = int(input("enter the value of b:"))
if a>b:
    max=a
else:
    max=b
flag=True
while flag:
    if (max%a==0 and max%b==0):
        lcm=max
        break
    else:
        max+=1
print("lcm of a and b is",lcm)'''


def gcd(a,b):
    if a==0:
        return b
    else:
        return gcd(b%a,a)
a = int(input("enter the value of a:"))
b = int(input("enter the value of b:"))
lcm=(a*b)//gcd(a,b)
print("lcm of a and b is:", lcm)








