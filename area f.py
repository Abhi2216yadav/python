n = int(input("How many terms: "))  # Get the number of terms (this seems unnecessary in the Armstrong number check)
num = n  # Store the original number for comparison
sum = 0  # Variable to store the sum of cubes of digits

while n > 0:
    digit = n % 10  # Get the last digit
    sum += digit ** 3  # Add the cube of the digit to the sum
    n //= 10  # Use integer division to remove the last digit

if sum == num:  # Check if the sum of cubes of digits equals the original number
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")
