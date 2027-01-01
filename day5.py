# Exercise 1

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

print(fruits[0])
print(fruits[-1])
print(len(fruits))
fruits[1] = "Pineapple"
print(fruits)

# Exercise 2

products = ["Laptop", "Mouse", "Keyboard"]
products.append("Monitor")
products.insert(1,"Webcam")
products.remove("Keyboard")
products.pop()
print(products)

# Exercise 3

prices = [1200, 500, 2500, 800, 3000, 1500]

print(sum(prices))
print(max(prices))
print(min(prices))
print(f"{sum(prices)/ len(prices):.2f}")
prices.sort()
print(prices)

# Exercise 4

products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 500},
    {"name": "Monitor", "price": 12000},
    {"name": "Keyboard", "price": 1500},
    {"name": "Printer", "price": 18000}
]

for product in products:
    print(product['name'], product['price'])

for product in products:
    if product['price'] > 10000:
        print(product)
    else:
        continue
#  We can also remove else statement. It will also work fine
count = 0
for product in products:
    if product['price'] > 10000:
        count += 1

print(count)

# Exercise 5

products = [
    {"name": "Laptop", "price": 50000, "stock": 3},
    {"name": "Mouse", "price": 500, "stock": 0},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 2},
    {"name": "Printer", "price": 18000, "stock": 6}
]

total_stock = 0
total_inventory_value = 0

out_of_stock = 0
low_stock = 0
sufficient_stock = 0

for product in products:
    total_stock += product['stock']
    total_inventory_value += product['price'] * product['stock']

    if product['stock'] < 0:
        print("Invalid stock")
    elif product['stock'] == 0:
        out_of_stock += 1

    elif product['stock'] > 0 and product['stock'] <= 5:
        low_stock += 1

    else:
        sufficient_stock += 1

print(total_stock)
print(total_inventory_value)
print(out_of_stock)
print(low_stock)
print(sufficient_stock)

# Exercise 6

employee = ("Gaurav", "IT", 26500, "GET")

print(employee[0])
print(employee[1])
print(employee[2])
print(len(employee))

try:
    employee[0] = "Rohit"
except TypeError:
    print("'tuple' object does not support item assignment")

# Exercise 7

prices = [100, 200, 300, 400]

total = 0

for i in range(0, len(prices)):
    total += prices[i]

print(total)

# Product Inventory Analyzer

products = [
    {"name": "Laptop", "price": 50000, "stock": 3},
    {"name": "Mouse", "price": 500, "stock": 0},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 2},
    {"name": "Printer", "price": 18000, "stock": 6}
]

total_products = len(products)
total_stock = 0
total_inventory_value = 0
out_of_stock = 0
low_stock = 0
sufficient_stock = 0


print("===== INVENTORY REPORT =====")
for product in products:
    if product['stock'] < 0:

        product_name = product['name']
        price = product['price']
        stock = "Invalid Stock"
        inventory_value = "Not Applicable"
        status = "Not valid"

    else:

        product_name = product['name']
        price = product['price']
        stock = product['stock']
        inventory_value = price * stock
        total_stock += stock
        total_inventory_value += inventory_value

        if stock == 0:
            status = "Out of Stock"
            out_of_stock += 1

        elif stock > 0 and stock <= 5:
            status = "Low Stock"
            low_stock += 1

        else:
            status = "Sufficient Stock"
            sufficient_stock += 1

    
    print(f"\nProduct: {product_name}\nPrice: {price}\nStock: {stock}\nInventory Value: ₹{inventory_value}\nStatus: {status}\n")


print("===== SUMMARY =====")
print(f"Total Products: {total_products}\nTotal Stock units: {total_stock}\nTotla Inventory Value: ₹{total_inventory_value}\nOut of Stock Products: {out_of_stock}\nLow Stock Prodcuts: {low_stock}\nSufficient Stock Products: {sufficient_stock}")



    
