"""
Python Conditional statements allow Python to execute different blocks of code depending on whether a condition is True or False.
Python has four main conditional structures:
if - Checks a condition
if-else	- Chooses between two outcomes
if-elif-else	- Checks multiple conditions
Nested if	- An if inside another if

"""

salary = 50000

if salary > 40000:
    print("You are eligible for a bonus.")
else:
    print("You are not eligible for a bonus.")

#Nested if statements allow you to check multiple conditions within another condition. Here's an example:
age = 16
has_license = True

if age >= 18:
    if has_license:
        print("You can drive.")
    else:
        print("You need a license to drive.")
else:
    print("You are too young to drive.")

#if-elif-else Statement Checks multiple conditions and executes the corresponding block of code for the first condition that evaluates to True. Here's an example:
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")


# match-case Statement (Python 3.10 and later) allows you to match a value against multiple patterns and execute the corresponding block of code for the first matching pattern. Here's an example:
day = 2

match day:
    case 1:
        print("It's Monday")
    case 2:
        print("It's Tuesday")
    case 3:
        print("It's Wednesday")
    case 4:
        print("It's Thursday")
    case 5:
        print("It's Friday")
    case 6:
        print("It's Saturday")
    case 7:
        print("It's Sunday")
    case _:
        print("Invalid day")

# Here's another example of using the match-case statement to handle different status codes:
status_code = 401

match status_code:
    case 200 | 201:
        print("Success")
    case 400 | 401 | 403:
        print("Client Error")
    case 500 | 502:
        print("Server Error")
    case _:
        print("Unknown Status")\

# ETL (Extract, Transform, Load) is a process used in data warehousing and data integration to extract data from various sources, transform it into a suitable format, and load it into a target database or data warehouse. Here's an example of using the match-case statement to handle different file types in an ETL process:

file_type = "parquet"

match file_type:
    case "csv":
        print("Read CSV file using pandas")
    case "json":
        print("Read JSON file")
    case "parquet":
        print("Read Parquet file using PySpark")
    case _:
        print("Unsupported file format")