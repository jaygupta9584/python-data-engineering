customers = [
    "  jay gupta  ",
    " RAHUL SHARMA ",
    "amit kumar  "
]

clean_customers = []

for customer in customers:
    cleaned_name = customer.strip().title()
    clean_customers.append(cleaned_name)

print(clean_customers)