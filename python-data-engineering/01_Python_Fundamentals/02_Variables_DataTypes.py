# Variable - A variable is a name that refers to an object in memory. Think of it as a label used to access a value.

employee_name = "Jay"
employee_age = 27
employee_salary = 45000

print(employee_name)
print(employee_age)
print(employee_salary)

# Using Conact 
print(f"Employee Name: {employee_name}, Age: {employee_age}, Salary: {employee_salary}")

print(employee_name + " " + str(employee_age) + " " + str(employee_salary))

# Variable naming rules .- Start with letter, Start with underscore

# Python is case-sensitive.
    # example.- These are two different variables.
name = "Rahul"
Name = "Amit"

print(name)
print(Name)


# Data types.- A data type defines the kind of value an object represents.
    # Python has several built-in data types.
    
# A. Integer – int - Stores whole numbers without decimal points.
age = 28
emp_id = 121
quantity = -10

print(type(age))


# B. Float – float - Stores decimal numbers. 
salary = 45000.50
percentage = 79.65
interest_rate = 7.6

print(type(salary))
    
# C. String – str - Strings can be written using single quotes, double quotes or triple quotes.

first_name = "Jay"
last_name = "Gupta"
city = 'Nagpur'
full_name = first_name + " " + last_name
desciption = """Pyhton is programming language"""

print(type(full_name))
print(full_name)

# D. Boolean – bool - Stores only two values: - True/False - Notice that the first letter must be uppercase.
is_active = True
is_deleted = False

print(type(is_active))
customer_status = False

if customer_status:
    print("Customer is active")
else :
    print("Customer is inactive")

# E. List – list - Store values in one variable. A list is ordered & mutable 
# Mutable means its contents can be changed.

employees = ["Priya", "Rahul", "Atul"]

employees.append("Jhon")

print(employees)
print(type(employees))

# F. Tuple – tuple - Store multiple values but cannot be modified after creation.

coordinates = (10, 20, 30)

print(coordinates)
print(type(coordinates))

# G. Set – set - Stores unique elements. Sets are unordered collections.
numbers = {10, 20, 20, 30, 30}

print(numbers)
print(type(numbers))

# H. Dictionary – dict - Stores data as key-value pairs. This is very important for API and JSON processing.
employee = {
    "id":101,
    "name":"Rahul",
    "salary": 45000
}
print(employee["id"])
print(employee["name"])
print(type(employee))

# I. NoneType - Represents the absence of a value.

middle_name = None

print(type(middle_name))


# Dynamic typing in Python - Python is dynamically typed. It does not require you to declare the data type of a variable before assigning a value.

# example - 
employee_id = 101
employee_name = "Rahul"
salary = 50000.50
is_active = True

print(type(employee_id))
print(type(employee_name))
print(type(salary))
print(type(is_active))

# You can also use isinstance(): is often useful when validating incoming data.
age = 25

print(isinstance(age, int))
print(isinstance(age, str))





