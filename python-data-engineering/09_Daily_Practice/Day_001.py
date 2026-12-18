employee_name = "Rahul"
age = 27
city = "Pune"
basic_salary = 40000
bonus = 5000
tax_percentage = 10.0

# Create variables for name, age and city. Print them.
# print(employee_name, age, city)

# Add two integer variables.
gross_salary = basic_salary + bonus

# Calculate the net salary after deducting 10% tax.
tax_amount = gross_salary * tax_percentage / 100

net_salary = gross_salary - tax_amount

# print("Employee:", employee_name)
# print("Gross Salary:", gross_salary)
# print("Tax:", tax_amount)
# print("Net Salary:", net_salary)

# Create an employee dictionary containing ID, name, salary and department.
employee = {
    "id":101,
    "name":"jay",
    "salary":45000.50,
    "department":"IT"
}

# Convert a list containing duplicates into unique values.
numbers = [10, 15, 25, 30, 30, 25, 10, 40, 50, 60, 50]

converted_list = list(set(numbers))

# print(converted_list)

# Given "100", "200", "300", convert all values into integers and calculate their sum.
number = ["100", "200", "300"]

for num in number:
    num_int = int(num)
    # print(num_int)
    # print(type(num_int))
    
# Create a customer record and validate its ID, age and active status.
customer = {
    "id":101,
    "name":"rahul",
    "age":27,
    "is_active":True
}
# print(isinstance(customer["id"], int))
# print(isinstance(customer["age"], int))
# print(isinstance(customer["is_active"], bool))


# Dynamic data validation
# Tasks:
# 1. Convert each value to the appropriate data type.
# 2. Store all values in a dictionary.
# 3. Print each key, value and data type.
# 4. Validate that age is greater than zero and salary is not negative.
# customer_id = "101"

customer_name = "Rahul"
age = "25"
salary = "-45000.50"
is_active = "True"

conv_age = int(age)
conv_salary = float(salary)
conv_is_active = bool(is_active)

if conv_age < 0:
    print(f"Age Must be greater than 0")
    
if conv_salary <= 0:
    print(f"Age Must be greater than 0")

cust_detail = {"customer_name": customer_name, "age": conv_age, "salary": conv_salary, "is_active": conv_is_active}

# print(f"Data Type: {type(cust_detail['customer_name'])} - {cust_detail['customer_name']}")
# print(f"Data Type: {type(cust_detail['age'])}  {cust_detail['age']}")
# print(f"Data Type: {type(cust_detail["salary"])}  {cust_detail["salary"]}")
# print(f"Data Type: {type(cust_detail["is_active"])}  {cust_detail["is_active"]}")


# Employee salary processing
# Tasks:
# 1. Convert salary strings into integers.
# 2. Calculate total salary.
# 3. Calculate average salary.
# 4. Find the highest salary.
employees = [
    {"name": "Rahul", "salary": "40000"},
    {"name": "Amit", "salary": "50000"},
    {"name": "Priya", "salary": "60000"}
]

# Convert salary strings into integers.
total_salary = 0
max_salary = 0
highest_paid_employee = ""
for emp in employees:
    emp["salary"] = int(emp["salary"])
    
    total_salary += emp["salary"]
    if emp["salary"] > max_salary:
        max_salary = emp["salary"]
        highest_paid_employee = emp["name"]
    
    
print(f"Highest Salary {max_salary} Highest paid employee {highest_paid_employee} Total Salary {total_salary}")
        
    # print(type(emp["salary"]))
    
# Calculate total salary
# total_salary = sum(emp["salary"] for emp in employees)
# max_salary = max(emp["salary"] for emp in employees)

# avg_salary = total_salary / len(employees)

# print("Total Salary:", total_salary)
# print("Average Salary:", avg_salary)
# print("Highest Salary:", max_salary)

# An ETL pipeline receives:
# Tasks:
# 1. Identify records with missing IDs.
# 2. Identify records with negative salaries.
# 3. Convert valid IDs and salaries to integers.
# 4. Separate valid and invalid records.
# 5. Print valid and invalid record counts.

records = [
    {"id": "101", "name": "Rahul", "salary": "45000"},
    {"id": None, "name": "Amit", "salary": "50000"},
    {"id": "103", "name": "Priya", "salary": "-1000"},
    {"id": "104", "name": "John", "salary": "60000"}
]

