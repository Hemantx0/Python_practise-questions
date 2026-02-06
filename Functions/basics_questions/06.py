#Write a function that:  Takes a number
#If the number is even, return its square
#If the number is odd, return its cube

def num(a):
    if a % 2 == 0:
        return pow(a,2)
    else:
        return pow(a,3)

a = int(input("Enter the number: "))
print(num(a))