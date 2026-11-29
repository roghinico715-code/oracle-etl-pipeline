print("Hello, I am learining Python!")

# Variables
name = input("Enter your name: ")
city = input("Enter your city: ")
experience = float(input("Enter your years of experience: "))
#uppercase the name and print the details
print(f"{name.upper()} is from {city} and has {experience} years of experience.")
#lowercase the name and print the details
print(f"{name.lower()} is from {city} and has {experience} years of experience.")
#titlecase the name and print the details
print(f"{name.title()} is from {city} and has {experience} years of experience.")

# salary and bonus calculation
salary = float(input("Enter your salary: "))
bonus_percentage = float(input("Enter your bonus percentage: "))
bonus_amount = (bonus_percentage / 100) * salary
print(f"Your bonus amount is: {bonus_amount}")
new_salary = salary + bonus_amount
print(f"Your new salary after adding the bonus is: {new_salary:,}")

# item cost calculation
price = float(input("Enter the price of the item: "))
quantity = int(input("Enter the quantity of the item: "))
total_cost = price * quantity
print(f"The total cost of the item is: {total_cost:,.2f}")  # formatted to 2 decimal places with commas