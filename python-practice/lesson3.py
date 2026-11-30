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
for s in salaries:
    print(f"{s:,.2f}")

# Exercise 3
