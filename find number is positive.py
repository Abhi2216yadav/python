import cmath
a=float(input("\nEnter the coefficient of x^2 :"))
b=float(input("\nEnter the coefficient of x:"))
c=float(input("\nEnter the real value:"))
a= (b*b-4*a*c)
if a>0:
    x1=(-b+cmath.sqrt(b*b-4*a*c))/(2*a)
    x2=(-b-cmath.sqrt(b*b-4*a*c))/(2*a)
    print("\n First Root is=",x1.real,"+",x1.imag,"i")
    print("\n Second Root is=",x2.real,"+",x2.imag,"i")
elif a==0:
    x1=-b/(2*a)
    print("\nRoot are repeted and real:")
else:
    x1=(-b+cmath.sqrt(b*b-4*a*c))/(2*a)
    x2=(-b-cmath.sqrt(b*b-4*a*c))/(2*a)
    print("\n First Root is=",x1)
    print("\n Second Root is=",x2)