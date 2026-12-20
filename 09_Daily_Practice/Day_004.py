files = [
    "employees.csv",
    "customers.csv",
    "products.csv",
    "sales.csv"
]

for file in files:
    print(f"Processing file: {file}")
    print(f"Loading data from {file} into the database...")
    # Here you can add code to process each file, such as reading data, performing analysis, etc.


# Print even numbers from 1 to 50

list_of_even_numbers = []
for num in range(1, 51):
    if (num % 2 == 0):
        list_of_even_numbers.append(num)

print(f"List of even numbers: {list_of_even_numbers}")

# Print odd numbers from 1 to 50

list_of_odd_numbers = []
for num in range(1, 51):
    if num % 2 !=0:
        list_of_odd_numbers.append(num)

print(f"List of odd numbers: {list_of_odd_numbers}")

# Print multiplication table of 5
list_of_multiplication_table = []
for i in range(1, 11):
    list_of_multiplication_table.append(5 * i)

print(f"Multiplication table of 5: {list_of_multiplication_table}")

# Calculate sum of numbers from 1 to 100 - Accumulator

sum_of_numbers = 0
for num in range(1, 101):
    sum_of_numbers += num

print(f"Sum of numbers from 1 to 100: {sum_of_numbers}")

# Print each character of "PYTHON"
for char in "PYTHON":
    print(char)

# Print all names from an employee list
employee_names = ["Alice", "Bob", "Charlie", "David", "Eva"]
for name in employee_names:
    print(name)

# Count numbers from 1 to 100 divisible by 5
count = 0 
for number in range(1, 101):
    if number % 5 == 0:
        count += 1
print(f"Count of numbers from 1 to 100 divisible by 5: {count}")