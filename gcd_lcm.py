# Problem: GCD and LCM
import math

def gcd(a, b):
    return math.gcd(a, b)

def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)

# Example
print(gcd(12, 18))  # 6
print(lcm(12, 18))  # 36
