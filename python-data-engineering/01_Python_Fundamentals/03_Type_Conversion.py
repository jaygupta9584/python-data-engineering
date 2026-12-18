# Type conversion - Type conversion means changing a value from one data type to another. 

# Functions.- 
# int() -	Integer
# float() - Float
# str()	- String
# bool() - Boolean
# list() - List
# tuple() - Tuple
# set() - Set
# dict() - Dictionary (from suitable key-value data) 

# String to integer
age = "25"

converted_age = int(age)
print(converted_age)
print(type(converted_age))

# Example 2: Integer to string
employee_id = 101

converted_emp_id = str(employee_id)

print(converted_emp_id)
print(type(converted_emp_id))

# Example 3: Integer to float
salary = 5000

converted_salary = float(salary)

print(converted_salary)
print(type(converted_salary))

# Example 4: List to set  - 

numbers = [10, 20, 30, 30, 40, 80, 80, 50]

converted_numbers = set(numbers)

print(converted_numbers)
print(type(converted_numbers))


# Important: Invalid type conversion 
age = "Rahul"

converted_age = int(age) # ValueError