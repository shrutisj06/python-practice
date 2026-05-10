"""""#alternate code
import math
p=map(int,input('Enter the coordinates of first point:').split())
q=map(int, input('Enter the coordinates of second point:').split())
ED= int(math.dist(p,q))
print(type(p))
print(ED)
"""







#source code
import math
x1,y1=map(int,input('Enter the coordinates of first point:').split())
x1,y1=int(x1),int(y1)
x2,y2= map(int,input('Enter the coordinates of second point:').split())
x2,y2=int(x2),int(y2)
dist=int(math.sqrt((x2-x1)**2+(y2-y1)**2))
print("The Euclidean Distance between two points is:", dist)
