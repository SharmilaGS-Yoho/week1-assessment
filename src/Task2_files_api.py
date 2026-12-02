import csv
import json
import os
from dotenv import load_dotenv # type: ignore
import requests

# files
with open("data/employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

print("Rows read:", len(employees))


with open("data/employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

high_earners = []

for emp in employees:
    if int(emp["salary"]) > 50000:
        high_earners.append(emp)

with open("data/high_earners.csv", "w", newline="") as file:
    fieldnames = employees[0].keys()

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))

# Api

load_dotenv()

api_key = os.getenv("API_KEY")

#print(api_key)



# first 3 users
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )

    users = response.json()

    for user in users[:3]:
        print(
            user["id"], "-",
            user["name"], "-",
            user["email"]
        )

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to server")


# 404
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to server")


url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=5)
users = response.json()

user_details = []

for user in users:
    details = {
        "id": user.get("id"),
        "name": user.get("name"),
        "email": user.get("email"),
        "city": user.get("address", {}).get("city"),
        "company": user.get("company", {}).get("name")
    }

    user_details.append(details)


with open("data/users.json", "w") as file:
    json.dump(user_details, file, indent=4)

