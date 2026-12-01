# Exercise 1
# import statments
import csv

#Employees Info
employees = [
    {"name":"rogh", "dept":"IT", "salary":50000},
    {"name":"inico", "dept":"admin", "salary":28000},
    {"name":"ram", "dept":"IT", "salary":55000},
    {"name":"ana", "dept":"finance", "salary":20000},
    {"name":"lily", "dept":"support", "salary":45000}
]

# Writer into CSV file with Employee info using DictWriter
with open("data/employees.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "dept", "salary"])
    writer.writeheader()
    writer.writerows(employees)

# Reading Employee Info from CSV file using DictReader
with open("data/employees.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

total = 0                               # to store the total salary

# names of the employees with salary > 40000
for i in range(0, 5):
    total += int(rows[i]["salary"])          # calculating the total salary
    if int(rows[i]["salary"]) > 40000:
        print(rows[i]["name"])
print(f"Total Salary: {total:,.2f}")