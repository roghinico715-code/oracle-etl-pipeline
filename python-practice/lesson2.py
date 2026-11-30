# salary classification program
salary = float(input("Enter your salary: "))
# if and else statements
if salary > 50000:
    print("High salary")
elif salary > 30000 and salary <= 50000:
    print("Medium salary")
else:
   print("Low salary")

# Print numbers from 1 to 10 using a for loop
for i in range(1, 11):
    print(i)

# Multiplication table for a given number
number = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

# Check if a number is even or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is an even number.")
else:
    print(f"{num} is an odd number.")

# password validation loop
password = ""
while password != "python123":
    password = input("Enter the password: ")
    if password != "python123":
        print("Incorrect password. Try again.")
print("Access granted!")