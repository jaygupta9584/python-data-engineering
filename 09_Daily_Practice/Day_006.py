# Check whether a number is a palindrome.
number_to_check = 12321
original_number = number_to_check

reversed_number = 0

while number_to_check > 0:
    digit = number_to_check % 10 
    reversed_number = (reversed_number * 10) + digit
    number_to_check //= 10

if original_number == reversed_number:
    print(f"{original_number} is a palindrome.")
else:
    print(f"{original_number} is not a palindrome.")

# Find all prime numbers between 1 and 100.
all_primes = []
for i in range(2, 101):
    is_prime = True
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            is_prime = False
            break
    if is_prime:
        all_primes.append(i)

print("Prime numbers between 1 and 100:")
print(all_primes)


# Find the frequency of each character in a string.

string_to_analyze = "hello world"
frequency = {}
for char in string_to_analyze:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("Character frequency in the string:")
for char, count in frequency.items():
    print(f"{char}: {count}")

# Find common elements between two lists without using sets.
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common_elements = []

for element in list1:
    if element in list2 and element not in common_elements:
        common_elements.append(element)

print(f"Common elements in lists: {common_elements}")



# Validate employee records
employees = [
    {"name": "Rahul", "age": 25, "salary": 30000},
    {"name": "Amit", "age": -5, "salary": 25000},
    {"name": "Priya", "age": 28, "salary": 40000},
    {"name": "John", "age": None, "salary": 20000},
    {"name": "John", "age": None, "salary": 20000},
    {"name": "John", "age": None, "salary": 20000},
    {"name": "Sara", "age": 30, "salary": -10000},
    {"name": "Sara", "age": 30, "salary": -10000},
    {"name": "Sara", "age": 30, "salary": -10000},
    {"name": "Mike", "age": 35, "salary": 50000}
]

valid_employees = []
invalid_employees = []

for employee in employees:
    if employee["age"] is not None and employee["age"] > 0 and employee["salary"] > 0:
        valid_employees.append(employee)
    else:
        invalid_employees.append(employee)

print("Valid employee records:")
for employee in valid_employees:
    print(employee)

print("\nInvalid employee records:")
for employee in invalid_employees:
    print(employee)

# Calculate total salary and average salary of employees
total_salary = 0
average_salary = 0
for employee in employees:
    total_salary += employee["salary"]
    average_salary = total_salary // len(employees)

print(f"\nTotal salary of valid employees: {total_salary}")
print(f"Average salary of valid employees: {average_salary}")

# Find duplicate employee names
employee_names = [employee["name"] for employee in employees]
duplicate_names = []
for name in employee_names:
    if employee_names.count(name) > 1 and name not in duplicate_names:
        duplicate_names.append(name)

print(f"Duplicate employee names: {duplicate_names}")