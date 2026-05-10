#source code
# a = int(input('Enter first number'))
# b = int(input('Enter second number'))
# if a>b:
#  temp=b
# else:
#  temp=a
# for i in range (1,temp+1):
#  if((a%i==0) and (b%i==0)):
#     gcd=i
# print('GCD of a and b is', gcd)



"""
#alternate code
def gcd(a,b):
 print("value of a",a,"value of b",b)
 if a==0:
    return b
 return gcd (b%a,a)
print("GCD of 108 and 15:",gcd(108,15))
print("GCD of 437 and 399",gcd(437,399))"""


def first_n_primes(n):
    def is_prime(num):
        if num<2:
            return False
        else:
            for i in range(2,int(num**0.5)+1):
             if num%i==0:
                return False

            return True

    primes=[]
    num=2
    while len(primes)<n:
        if is_prime(num):
            primes.append(num)
        num+=1
    print('prime numbers are',primes)
print (first_n_primes(20))