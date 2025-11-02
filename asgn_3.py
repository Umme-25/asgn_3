#Assignment 3
#Task 1 -> Factorial using functioon
num = int(input("Enter a number :"))
def fact(n):
    if n < 2:
        return 1
    else:
        return n * fact(n-1)
    
result = fact(num)
print(f"Factorial of {num} is: {result}")

#Task 2 -> Calculation by Math module
import math #Importing math module
number = int(input("Enter a numer:"))
#using module to calculate given functions.
square_root = math.sqrt(number)
logarithm = math.log(number)
sine = math.sin(number)
#Displaying the result.
print(f"Square root:{square_root}")
print(f"Logarithm:{logarithm}")
print(f"Sine:{sine}")