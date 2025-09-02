import math
a=int(input("\nEnter x**2 coeficient no :"))
b=int(input("\nEnter x coficient no :"))
c=int(input("\nEnter Constant value :"))
x1=-b+math.sqrt(b**2-4*a*c)/2*a
x2=-b-math.sqrt(b**2-4*a*c)/2*a
print("\nFirst Answer is =",x1)
print("\nSecond Answer is =",x2)

 