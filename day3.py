# Exercise 1

for num in range(1,21):
    print(num)

for num in range(1,21):
    if num % 2 == 0:
        print(num)

# Exercise 2

num = int(input("Enter the integer : "))

for i in range(1,11):
    print(f"{num} X {i} = {num * i}")

# Exercise 3

total = 0 

for num in range(1,101):
    total += num

print(f"Total sum of number between 1 to 100 is {total}.")

# Exercise 4

prices = [120, 450, 800, 150, 2000, 75]

total = 0

for price in prices:
    print(f"Price : {price}")
    total += price

print(f"Total price is {total}")

# Exercise 5

stock_quantity = [0, 12,3, -1, 8, 5, 0, 20]

for stock in stock_quantity:

    if stock < 0:
        print(f"Record : {stock} | Status : Invalid stock")
    elif stock == 0:
        print(f"Record : {stock} | Status : Out of stock")
    elif stock > 0 and stock <= 5:
        print(f"Record : {stock} | Status : Low stock")
    else:
        print(f"Record : {stock} | Status : Stock sufficient")


# Exercise 6

purchase_amounts = [1000, 2000, 3500, 5000, 8000]

for amount in purchase_amounts:
    if amount >= 5000:
        discount_amount = (10 * amount) / 100
        print(f"Discount : {discount_amount}  | Payable amount : {amount - discount_amount}")

    elif amount >= 2000:
        discount_amount = (5 * amount) / 100
        print(f"Discount : {discount_amount}  | Payable amount : {amount - discount_amount}")
    else:
        discount_amount = 0
        print(f"Discount : {discount_amount}  | Payable amount : {amount - discount_amount}")

# Exercise 7

count = 10

while count > 0:
    print(count)
    count -= 1


count = 1
total = 0

while count <= 10:
    total += count
    count += 1

print(f"Total sum of number between 1 to 10 is {total}")

# Exercise 8

for num in range(1,21):

    if num % 3 == 0:
        continue
    print(num)

for num in range(1,21):

    if num == 12:
        break
    print(num)

# Inventory Summary

products = [ {'name': 'Laptop', 'price': 50000, 'stock': 3}, {'name': 'Mouse', 'price': 500, 'stock': 0}, {'name': 'Keyboard', 'price': 1500, 'stock': 8}, {'name': 'Monitor', 'price': 12000, 'stock': 2} ]

count = 0
total_stock = 0
total_inventory = 0

for product in products:
    print(f"Product name : {product['name']} | Price : {product['price']} | Stock : {product['stock']} | Total inventory : {product['price'] * product['stock']}")
    total_stock += product['stock']
    total_inventory += product['price'] * product['stock']
    if product['stock'] == 0:
        count += 1

print(f"Total Zero stock product count is {count}")
print(f"Total stock units are {total_stock}")
print(f"Total inventory values are {total_inventory}")

# Debugging exercise

quantities = [10, 20, 30]
total = 0

for quantity in quantities:
    total += quantity

print(total)




