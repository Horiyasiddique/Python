# Objective: Write a Python program that determines the electricity rate per unit based on the number of units consumed using input(), if, elif, and else.

# Assignment Requirements
# Ask the user to enter their name.
# Ask the user to enter the number of electricity units consumed.
# Use if, elif, and else to determine the rate per unit.
# Electricity Rate Table
# Units Consumed
# Rate per Unit
# 0–100
# Rs. 10
# 101–200
# Rs. 15
# 201–300
# Rs. 20
# Above 300
# Rs. 25

# Expected Output
# Enter customer name: Ahmed
# Enter electricity units: 250

# Customer Name: Ahmed
# Units Consumed: 250
# Rate Per Unit: Rs. 20

customer_name = input("Enter customer name: ")
units = int(input("Enter electricity units: "))

if units <= 100:
    rate = 10
elif units <= 200:
    rate = 15
elif units <= 300:
    rate = 20
else:
    rate = 25
    
print("\nCustomer Name:", customer_name)
print("Units Consumed:", units)
print("Rate Per Unit: Rs.", rate)