# Exercise 1

def greet_user(name):
    print(f"Hi {name}! Welcome to Python Backend Roapmap course.")

greet_user("Gaurav Kumar")

# Exercise 2

def calculate_square(number):
    return number* number

result = calculate_square(4)
print(result)

# Exercise 3

def calculate_total(price, quantity):
    inventory_amount = price * quantity

    return inventory_amount

print(calculate_total(12000, 4))

# Exercise 4

def calculate_discount(amount):

    if amount >= 5000:
        discount_amount = amount * 10 /100

    elif amount >= 2000:
        discount_amount = amount * 5/100
    elif amount >=0:
        discount_amount = 0
    else:
        return "Invalid amount"


    return discount_amount

print(calculate_discount(6000))

# Exercise 5

def check_stock(stock):

    if stock < 0:
        return "Invalid Stock"
    elif stock == 0:
        return "Out of Stock"
    elif stock <= 5:
        return "Low stock"
    else:
        return "Sufficient Stock"

print(check_stock(-1))

# Exercise 6

def tax_add(amount):
    tax_amount = amount * 18 / 100

    return tax_amount

amounts = [100, 250, 500, 750]

for amount in amounts:
    tax = tax_add(amount)
    print(f"Total price is {amount + tax}")

# Exercise 7

def create_product(name, price, stock = 0):
    print(f"Product name : {name} | Price : {price} | Stock : {stock}")


create_product("Laptop", 42000, 4)

# Inventory Management Functions

def calculate_inventory_value(price, stock):
    inventory_value = price * stock

    return inventory_value

def check_stock(stock):

    if stock < 0:
        return "Invalid Stock"
    elif stock == 0:
        return "Out of Stock"
    elif stock <= 5:
        return "Low stock"
    else:
        return "Sufficient Stock"

def calculate_total_inventory(products):

    total_inventory_value = 0
    for product in products:
        print(f"Product : {product['name']}\nPrice : {product['price']}\nStock : {product["stock"]}\nInventory Value : {calculate_inventory_value(product['price'], product['stock'])}\nStock Status : {check_stock(product['stock'])}\n")

        total_inventory_value += calculate_inventory_value(product['price'], product['stock'])

    return total_inventory_value

products = [
    {"name": "Laptop", "price": 50000, "stock": 3},
    {"name": "Mouse", "price": 500, "stock": 0},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 2}
]

print(f"Total inventory value :₹{calculate_total_inventory(products)}")

# Test question

def calculate_total(price, quantity):
    print(price * quantity)

result = calculate_total(1000, 5)
print(result)


