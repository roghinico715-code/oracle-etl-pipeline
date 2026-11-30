# Exercise 1
# List of Salaries
salaries = [30000, 45000, 52000, 70000, 35000, 90000]

# Total of all Salaries
print(f"Total of Salaries: {sum(salaries):,.2f}")

# Average Salary
print(f"Average Salary: {sum(salaries) / len(salaries):,.2f}")

# Highest Salary
print(f"Highest Salary: {max(salaries):,.2f}")

# Lowest Salary
print(f"Lowest Salary: {min(salaries):,.2f}")

# Exercise 2
# Salaries higher then 40000
high = [s for s in salaries if s > 40000]
print("Salaries higher then 40000:")
for s in high:
    print(f"{s:,.2f}")

# Exercise 3
personal_info = {
    "name":"rogh",
    "city":"Bangalore",
    "experience":"3.5",
    "skills":["SQL", "Java", "PL/SQL"]
}

# print as key and value pairs
for key, value in personal_info.items():
    print(key, value)

# Exercise 4
# list of employess
employees = [
    {"name":"rogh", "dep":"IT", "salary":50000},
    {"name":"inico", "dep":"admin", "salary":28000},
    {"name":"ram", "dep":"IT", "salary":55000},
    {"name":"ana", "dep":"finance", "salary":20000}
]

# names of the employees with salary > 40000
for emp in employees:
    if emp["salary"] > 40000:
        print(emp["name"])

# Total salary of the list
total = 0
for emp in employees:
    total += emp["salary"]
print(f"Total Salary: {total}")

# Exercise 5
# function
def is_even(number):
    return number % 2 == 0

# List of numbers to test
numbers = [4, 10, 25]

# Calling the function
for n in numbers:
    print(is_even(n))

# Challenge
# Function definition
def get_stats(numbers):
    total = sum(numbers)
    return total, total/len(numbers), max(numbers), min(numbers)

# Using the list of Salaries to call get_stats
total, average, highest, lowest = get_stats(salaries)
print(total, average, highest, lowest)