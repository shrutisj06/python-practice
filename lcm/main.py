""""#source code
a = int(input('Enter the first number: '))
b = int(input('Enter the second number: '))

if a > b:
    greater = a
else:
    greater = b

flag = True

while flag:
    if (greater % a == 0) and (greater % b == 0):
        lcm = greater
        break
    else:
        greater += 1

print('LCM of', a, 'and', b, 'is:', lcm)
"""

#alternate code
a=int(input('enter first number'))
b=int(input('enter second number'))
def gcd(a,b):
 if a==0:
  return b
 return gcd (b%a,a)
print("gcd of a and b:",gcd(a,b))
c=a*b/gcd(a,b)
print ('lcm of two number is c=',c)