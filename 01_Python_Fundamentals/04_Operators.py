"""
Python Operators - Operators are special symbols in python that carry out arithmetic or logical computation.

Pyhton has seven major types of operators:
1.- Arithemetic Operators
2.- Comparison Operators
3.- Assignment Operators
4.- Logical Operators
5.- Identity Operators
6.- Membership Operators
7.- Bitwise Operators 
"""
# Arithemetic Operators - Examples
a = 10
b = 5
print("Addition:", a + b)          # Addition
print("Subtraction:", a - b)       # Subtraction
print("Multiplication:", a * b)    # Multiplication 
print("Division:", a / b)          # Division
print("Floor Division:", a // b)   # Floor Division
print("Modulus:", a % b)           # Modulus
print("Exponentiation:", a ** b)   # Exponentiation
print("\n")

# Comparison Operators - Examples
x = 10
y = 20
print("Equal:", x == y)             # Equal
print("Not Equal:", x != y)         # Not Equal
print("Greater than:", x > y)       # Greater than
print("Less than:", x < y)          # Less than
print("Greater than or equal to:", x >= y)  # Greater than or equal to
print("Less than or equal to:", x <= y)     # Less than or equal to
print("\n")

# Assignment Operators - Examples
c = 10
print("c =", c)                     # Assignment
c += 5
print("c += 5:", c)                 # Addition Assignment
c -= 3
print("c -= 3:", c)                 # Subtraction Assignment
c *= 2
print("c *= 2:", c)                 # Multiplication Assignment
c /= 4
print("c /= 4:", c)                 # Division Assignment
c //= 2
print("c //= 2:", c)                # Floor Division Assignment
c %= 3
print("c %= 3:", c)                 # Modulus Assignment
c **= 2
print("c **= 2:", c)                # Exponentiation Assignment
print("\n")

# Logical Operators - Examples
p = True
q = False
print("Logical AND:", p and q)      # Logical AND
print("Logical OR:", p or q)        # Logical OR
print("Logical NOT:", not p)        # Logical NOT
print("Logical NOT:", not q)        # Logical NOT
print("\n")

# Identity Operators - Check whether two variables refer to the same object.  Examples
m = [1, 2, 3]
n = [1, 2, 3]
print("Identity 'is':", m is n)     # Identity 'is'
print("Identity 'is not':", m is not n)  # Identity 'is not
print("\n")

# Membership Operators - Check whether a value exists in a collection  Examples
list1 = [1, 2, 3, 4, 5]
print("Membership 'in':", 3 in list1)      # Membership 'in'
print("Membership 'not in':", 6 not in list1)  # Membership 'not in'
print("\n")

# Bitwise Operators - Check whether two variables refer to the same object.  Examples
num1 = 10  # Binary: 1010
num2 = 4   # Binary: 0100
print("Bitwise AND:", num1 & num2)         # Bitwise AND
print("Bitwise OR:", num1 | num2)          # Bitwise OR
print("Bitwise XOR:", num1 ^ num2)         # Bitwise XOR
print("Bitwise NOT:", ~num1)              # Bitwise NOT
print("Left Shift:", num1 << 1)           # Left Shift
print("Right Shift:", num1 >> 1)           # Right Shift
