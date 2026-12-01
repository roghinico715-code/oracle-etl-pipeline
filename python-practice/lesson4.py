# Exercise 1
# import statments
import csv
import json

# Variables
# Employees Info
employees = [
    {"name":"rogh", "dept":"IT", "salary":50000},
    {"name":"inico", "dept":"admin", "salary":28000},
    {"name":"ram", "dept":"IT", "salary":55000},
    {"name":"ana", "dept":"finance", "salary":20000},
    {"name":"lily", "dept":"support", "salary":45000}
]
total = 0       # to store the total salary
high = ""       # to store the high earning employee names
user_salary = 0 # to store the salary entered by user

# Writer into CSV file with Employee info using DictWriter
with open("data/employees.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "dept", "salary"])
    writer.writeheader()
    writer.writerows(employees)

# Reading Employee Info from CSV file using DictReader
with open("data/employees.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

for i in range(0, 5):
    total += int(rows[i]["salary"])          # calculating the total salary
    if int(rows[i]["salary"]) > 40000:       # names of the employees with salary > 40000
        high = rows[i]["name"]
        print(high)
        # Exercise 2
        # Writing the high earning employee names into a csv file
        with open("data/high_earners.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([high])
print(f"Total Salary: {total:,.2f}")

# Exercise 3
# writing full employee info into a json file
with open("data/employees.json", "w") as f:
    json.dump(employees, f, indent=2)

# Loading the data and print number of records from a json file
with open("data/employees.json") as f:
    loaded = json.load(f)
    print(f"Number of records: {len(loaded)}")

# Exercise 4
# read CSV function
def read_csv(path):
    with open(path, "r", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        return rows

# Exception Handling
# First test with correct file name
try:
    print("Test 1:")
    print(read_csv("data/employees.csv"))
except FileNotFoundError:
    print("File not found, check the path")

# Second test with wrong file name
try:
    print("Test 2:")
    print(read_csv("data/workers.csv"))
except FileNotFoundError:
    print("File not found, check the path")

# Challenge
# Get employee salary with Excepting handing
while True:
    try:
        user_salary = input("Enter your Salary: ")
        user_salary = float(user_salary)
        print(f"User Salary: {user_salary:,.2f}")
        break
    except ValueError:
        print("Please enter a valid salary!")