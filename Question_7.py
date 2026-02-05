"""
Write a program to count the total number of vowels ($a, e, i, o, u$) present in a given sentence.

Given Input: sentence = "Learning Python is fun!"

Expected Output: Number of vowels: 6
"""

sentence = "Learning Python is fun!"
vowels = "aeiou"
count = 0

for i in sentence.lower():
    if i in vowels:
        count += 1
print(count)