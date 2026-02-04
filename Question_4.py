""" Write a program to swap the values of two variables, a and b, with using a third temporary variable.

Given Input: a = 5, b = 10

Expected Output:
Before Swap: a = 5, b = 10
After Swap: a = 10, b = 5

"""

a = 5
b = 10
c = 0
print(f"Before Swap: a = {a}, b = {b}")
c = a
a = b
b = c
print(f"after Swap: a = {a}, b = {b}")
