# Find the factorial of a number.

number = 5
factorial = 1

for i in range(1, number + 1):
    if i == 0 or i == 1:
        factorial *= 1
    factorial *= i

print(f"The factorial of {number} is: {factorial}")

# Reverse a number using a while loop.

number_to_reverse = 12345
reversed_number = 0

while number_to_reverse > 0:
    digit = number_to_reverse % 10
    reversed_number = (reversed_number * 10) + digit
    number_to_reverse //= 10

print(f"The reversed number is: {reversed_number}")

# Count the number of digits in an integer.

number_of_digits = 12345885
count = 0

while number_of_digits > 0:
    number_of_digits //= 10
    count += 1

print(f"The number of digits is: {count}")

# Check whether a number is prime.
number_to_check = 29
is_prime = True

if number_to_check > 1:
    for i in range(2, int(number_to_check ** 0.5) + 1):
        if number_to_check % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{number_to_check} is a prime number.")
else:
    print(f"{number_to_check} is not a prime number.")

# Print the Fibonacci series up to 10 terms.
a, b = 0, 1
fibonacci_series = []
for _ in range(10):
    fibonacci_series.append(a)
    a, b = b, a + b

print(f"The Fibonacci series up to 10 terms is: {fibonacci_series}")


# Find the largest number in a list without using max().
numbers = [10, 5, 8, 20, 3]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print(f"The largest number is: {largest}")

# Find the sum of all even numbers in a list. 
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

sum_of_even_numbers = 0
for num in numbers:
    if num % 2 == 0:
        sum_of_even_numbers += num

print(f"The sum of all even numbers is: {sum_of_even_numbers}")

# Remove duplicate values from a list using loops.
list_with_duplicates = [1, 2, 3, 2, 4, 5, 1, 6]
unique_list = []

for num in list_with_duplicates:
    if num not in unique_list:
        unique_list.append(num)

print(f"The list after removing duplicates is: {unique_list}")

# Print this pattern:
# *
# **
# ***
# ****
# *****

for i in range(1, 6):
    print('*' * i)