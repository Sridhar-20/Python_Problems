# Problem: Palindrome Number
def is_palindrome(x):
    return str(x) == str(x)[::-1]

# Example
print(is_palindrome(121))  # True
print(is_palindrome(-121)) # False
