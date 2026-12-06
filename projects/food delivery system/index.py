distance = float(input("Enter your distance in Km: "))
weather = input("Enter weather: (sunny/rainy)")
order_amount = float(input("Enter your order amount: "))

def food_delivery(distance, weather, order_amount):
    time = 15
    add_on = distance * 5
    total_time = time + add_on

    if weather == "rainy":
        total_time += 20

    if distance > 10:
        total_time += 10

    delivery_charges = 50 * distance

    if order_amount >= 2000:
        delivery_charges = 0

    return total_time, delivery_charges

total_time, delivery_charges = food_delivery(distance, weather, order_amount)
final_amount = order_amount + delivery_charges

print("\n\n")
print("="*60)
print(f"Distance: {distance}")
print(f"Weather: {weather}")
print(f"Order Amount: {order_amount}")
print(f"Delivery Charges: {delivery_charges}")
print(f"Total time: {total_time}")
print(f"Total Amount: {final_amount}")