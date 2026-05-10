def gcd(a,b):
 print("value of a",a,"value of b",b)
 if a==0:
  return b
 return gcd (b%a,a)
print("GCD of 25 and 95:",gcd(25,95))
