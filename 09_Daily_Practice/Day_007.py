'''
ETL record processing

Create a program that:
- Reads a list of customer records.
- Skips records with missing customer IDs using continue.
- Stops processing when a record has an invalid status using break.
- Counts successfully processed records.
'''

customer_records = [
    {"customer_id": 1, "name": "Alice", "status": "active"},
    {"customer_id": 2, "name": "Bob", "status": "active"},
    {"customer_id": None, "name": "Charlie", "status": "active"},
    {"customer_id": 4, "name": "David", "status": "inactive"},
    {"customer_id": 5, "name": "Eva", "status": "active"},
    {"customer_id": 6, "name": "Frank", "status": "invalid"},
    {"customer_id": 7, "name": "Grace", "status": "active"},
    {"customer_id": 8, "name": "Hannah", "status": "active"},
    {"customer_id": 9, "name": "Ian", "status": "active"},
    {"customer_id": 10, "name": "Jack", "status": "active"},
    {"customer_id": 11, "name": "Karen", "status": "active"},
    {"customer_id": 12, "name": "Leo", "status": "active"},
    {"customer_id": 13, "name": "Mia", "status": "active"},
    {"customer_id": 14, "name": "Nina", "status": "active"},
    {"customer_id": 15, "name": "Oscar", "status": "active"},
    {"customer_id": 16, "name": "Paul", "status": "active"},
    {"customer_id": 17, "name": "Quinn", "status": "active"},
    {"customer_id": 18, "name": "Rachel", "status": "active"},
    {"customer_id": 19, "name": "Sam", "status": "active"},
    {"customer_id": 20, "name": "Tina", "status": "active"}
]



for record in customer_records:
    if record["customer_id"] is None:
        print(f"Skipping record with missing customer ID: {record}")
        continue

    if record["status"] == "invalid":
        print(f"Stopping processing due to invalid status in record: {record}")
        break

    print(f"Processing record: {record}")