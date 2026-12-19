customer_age = 25

if customer_age is None:
    print("Reject: Age is missing")

elif customer_age < 0:
    print("Reject: Invalid age")

elif customer_age < 18:
    print("Reject: Customer must be an adult")

else:
    print("Valid record: Ready to load")

# match-case Statement Example
department = "HR"

match department:
    case "HR":
        print("Human Resources Department")
    case "IT":
        print("Information Technology Department")
    case "Finance":
        print("Finance Department")
    case _:
        print("Unknown Department")

# Here's an example of using the match-case statement with conditions:
age = 25

match age:
    case x if x < 18:
        print("Minor")
    case x if x >= 18 and x < 60:
        print("Adult")
    case x if x >= 60:
        print("Senior Citizen")