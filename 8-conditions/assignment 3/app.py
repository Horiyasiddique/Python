products = ["Laptop", "Mouse", "Keyboard", "Headphones", "Monitor"]
prices = [85000, 1500, 4500, 7000, 35000]
stock = [3, 10, 5, 0, 2]

# Take input for three products

first_product = input("Enter first product: ").title()
first_quantity = int(input("Enter quantity: "))

second_product = input("Enter second product: ").title()
second_quantity = int(input("Enter quantity: "))

third_product = input("Enter third product: ").title()
third_quantity = int(input("Enter quantity: "))

total1 = 0
total2 = 0
total3 = 0
discount = 0

if first_product in products:
    print ('exist')
    p1 = products.index(first_product)
    # print(p1)
    # print(prices[p1])
    # print(stock[p1])
    if stock[p1]<first_quantity:
        print('out of stock')
    else:
        print('in stock')
        total1 = prices[p1] * first_quantity
        print(total1)
else:
    print('not exist')

if second_product in products:
    print ('exist')
    p2 = products.index(second_product)
    # print(p2)
    # print(prices[p2])
    # print(stock[p2])
    if stock[p2]<second_quantity:
            print('out of stock')
    else:
            print('in stock')
            total2 = prices[p2] * second_quantity
            print(total2)
else:
    print('not exist')

if third_product in products:
    print ('exist')
    p3 = products.index(third_product)
    # print(p3)
    # print(prices[p3])
    # print(stock[p3])
    if stock[p3]<third_quantity:
            print('out of stock')
    else:
            print('in stock')
            total3 = prices[p3] * third_quantity
            print(total3)
else:
    print('not exist')

total = total1 + total2 + total3
print('total price: ', total)


if total > 20000:
    discount = total * 0.05
    print(discount)
elif total > 50000:
     discount = total * 0.10
     print(discount)
elif total > 100000:
    discount = total * 0.20

print ("discount: ", discount)
print("price after discount: ", total - discount)