# Python Strings A string is a sequence of characters enclosed in single quotes, double quotes, or triple quotes. Every character in a string has an index. Python indexing starts from 0.
name = "Jay"
city = 'Katni'
message = """Welcome to Python"""

text = "PYTHON"

print(text[0])   # P
print(text[-1])  # N
print(text[-2])  # O

# String Slicing - The stop index is excluded.
# Syntax: string[start:stop:step]

text = "PYTHON"

print(text[0:3])  # PYT
print(text[2:5])  # THO
print(text[:4])   # PYTH
print(text[2:])   # THON
print(text[::-1]) # NOHTYP

# String Immutability - Strings are immutable in Python. This means you cannot change a character directly after creating a string.

name = "Python"

# This causes an error:
# name[0] = "J"

name = "Python"
name = "J" + name[1:]

print(name)

# upper() - Uppercase - "jay".upper()
# lower() - Lowercase - "JAY".lower()
# title() - Title case - "jay gupta".title()
# capitalize() - 	First character uppercase - "python".capitalize()
# strip() - Remove outer spaces - 	" Jay ".strip()
# replace() - Replace text - "Java".replace("Java","Python")
# split() - Convert into list - "A,B,C".split(",")
# join() - Join strings - "-".join(["A","B"])
# find() - Find position - "Python".find("t") 
# count() - 	Count occurrences - "banana".count("a")
# startswith() - Check beginning - "Python".startswith("Py")
# endswith() - Check ending - "file.csv".endswith(".csv")

name = "  jay gupta  "

print(name.strip())
print(name.upper())
print(name.title())

employees = "Rahul,Jay,Amit"

employee_list = employees.split(",")

print(employee_list)

employees = ["Rahul", "Jay", "Amit"]
result = " | ".join(employees)

print(result)

# String Formatting f-string (recommended)

name = "Jay"
age = 28

print(f"My name is {name} and my age is {age}")

price = 1000
quantity = 5

print(f"Total amount: {price * quantity}")


print("123".isdigit())       # True
print("Jay".isalpha())       # True
print("Jay123".isalnum())    # True
print("hello".islower())     # True
print("HELLO".isupper())     # True
print("   ".isspace())       # True