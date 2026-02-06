# 4.Write a function to check if a number is positive or negative.

def num(a):
    if a < 0:
        return "negative"
    elif a == 0:
        return "zero"
    else:
        return "positive"

a = int(input("Enter a num: "))
print(num(a))