products = ["Laptop", "Mouse", "Keyboard", "Headphones", "Monitor"]
prices = [85000, 1500, 4500, 7000, 35000]
stock = [3, 10, 5, 0, 2]

cart = []
total = 0

# Take input for three products

first_product = input("Enter first product: ").title()
first_quantity = int(input("Enter quantity: "))

second_product = input("Enter second product: ").title()
second_quantity = int(input("Enter quantity: "))

third_product = input("Enter third product: ").title()
third_quantity = int(input("Enter quantity: "))


# Check first product

if first_product in products:
    index = products.index(first_product)

    if 0 < first_quantity <= stock[index]:
        subtotal = prices[index] * first_quantity
        cart.append([first_product, first_quantity, subtotal])
        total += subtotal
        stock[index] -= first_quantity

    else:
        print(first_product, "is out of stock or insufficient stock!")

else:
    print(first_product, "does not exist!")


# Check second product

if second_product in products:
    index = products.index(second_product)

    if 0 < second_quantity <= stock[index]:
        subtotal = prices[index] * second_quantity
        cart.append([second_product, second_quantity, subtotal])
        total += subtotal
        stock[index] -= second_quantity

    else:
        print(second_product, "is out of stock or insufficient stock!")

else:
    print(second_product, "does not exist!")


# Check third product

if third_product in products:
    index = products.index(third_product)

    if 0 < third_quantity <= stock[index]:
        subtotal = prices[index] * third_quantity
        cart.append([third_product, third_quantity, subtotal])
        total += subtotal
        stock[index] -= third_quantity

    else:
        print(third_product, "is out of stock or insufficient stock!")

else:
    print(third_product, "does not exist!")


# Calculate discount

discount = 0

if total > 100000:
    discount = total * 0.20
elif total > 50000:
    discount = total * 0.10
elif total > 20000:
    discount = total * 0.05


# Additional Laptop and Mouse discount

if ("Laptop" in [item[0] for item in cart]
    and "Mouse" in [item[0] for item in cart]):

    discount += (total - discount) * 0.05


# Delivery charges

final_bill = total - discount

if final_bill > 70000:
    delivery_charges = 0
else:
    delivery_charges = 500

final_bill += delivery_charges


# Most expensive purchased product

most_expensive_product = "None"
highest_price = 0

if first_product in products and any(item[0] == first_product for item in cart):
    highest_price = prices[products.index(first_product)]
    most_expensive_product = first_product

if second_product in products and any(item[0] == second_product for item in cart):
    if prices[products.index(second_product)] > highest_price:
        highest_price = prices[products.index(second_product)]
        most_expensive_product = second_product

if third_product in products and any(item[0] == third_product for item in cart):
    if prices[products.index(third_product)] > highest_price:
        highest_price = prices[products.index(third_product)]
        most_expensive_product = third_product


# Print receipt

print("\n========== FINAL RECEIPT ==========")

print("Purchased Items:", cart)
print("Subtotal:", total)
print("Discount:", discount)
print("Delivery Charges:", delivery_charges)
print("Final Bill:", final_bill)

print("Most Expensive Product:", most_expensive_product)

print("Updated Stock:", stock)

print("Thank you for shopping!")
