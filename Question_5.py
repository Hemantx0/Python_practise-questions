"""
 Write a program that calculates the factorial of a given number (e.g., 5!) using a for loop.

 Given Input: number = 5

Expected Output: The factorial of 5 is 120

"""

print("--------Determining the factorial of number--------")
n = int(input("enter the number : "))
factorial = 1

for i in range(1, n+1):
       factorial *= i 
print(factorial)