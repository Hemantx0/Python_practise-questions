"""
Write a function to remove characters from a string starting from index 0 up to n and return a new string.

Given Input:
remove_chars("pynative", 4)
remove_chars("pynative", 2)

Expected Output:
tive
native


"""

word = input("Enter your word : ")
n = int(input("No : "))
m = int(input("No : "))
remove_chars1 = word[n:]
remove_chars2 = word[m:]
print(remove_chars1)
print(remove_chars2)

#--------------------------------------
""" Another solution using functions """
#def remove_chars(word, n):
#    print('Original string:', word)
#    res = word[n:]
#    return res

#print("Removing characters from a string")
#print(remove_chars("pynative", 4))
#print(remove_chars("pynative", 2))