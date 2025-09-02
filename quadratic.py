import cmath  # Import cmath to handle complex numbers

a = float(input("\nEnter the coefficient of x^2 :"))
b = float(input("\nEnter the coefficient of x:"))
c = float(input("\nEnter the real value:"))

# Calculate the discriminant
discriminant = b*b - 4*a*c

# Check if discriminant is positive, zero or negative
if discriminant > 0:
    x1 = (-b + cmath.sqrt(discriminant)) / (2 * a)
    x2 = (-b - cmath.sqrt(discriminant)) / (2 * a)
    print("\nFirst Root is:", x1.real, "+", x1.imag, "i")
    print("\nSecond Root is:", x2.real, "+", x2.imag, "i")
elif discriminant == 0:
    x1 = -b / (2 * a)
    print("\nThe root is real and repeated:", x1)
else:
    x1 = (-b + cmath.sqrt(discriminant)) / (2 * a)
    x2 = (-b - cmath.sqrt(discriminant)) / (2 * a)
    print("\nFirst Root is:", x1)
    print("\nSecond Root is:", x2)
