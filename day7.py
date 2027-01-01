# Exercise 1

name = input("Enter employee name: ")
salary = float(input("Enter the salary: "))
while salary < 0:
    print("Enter Positive value")
    salary = float(input("Enter the salary: "))

bonus = float(input("Enter the bonus amount: "))
while bonus < 0:
    print("Enter Positive value")
    bonus = float(input("Enter the bonus amount: "))

total_salary = salary + bonus

if total_salary > 50000:
    print("High Salary")
else:
    print("Regular Salary")

# Exercise 2

for num in range(1,21):
    print(num, end = " ")

for num in range(1,21):
    if num % 2 == 0:
        print(num, end = " ")

sum_of_odd_num = 0
for num in range(1,21):
    if num % 2 != 0:
        sum_of_odd_num += num
print(sum_of_odd_num)

for num in range(1,21):
    if num % 5 == 0:
        print(num, end = " ")

# Exercise 3

def calculate_total(prices):
    total = 0
    for price in prices:
        total += price
    return total

def find_max_price(prices):
    max_price = prices[0]
    for price in prices[1:]:
        if price > max_price:
            max_price = price
    return max_price

def find_min_price(prices):
    min_price = prices[0]
    for price in prices[1:]:
        if price < min_price:
            min_price = price
    return min_price

def filter_expensive(prices):
    expensive_product = []
    for price in prices:
        if price > 1000:
            expensive_product.append(price)
    return expensive_product

prices = [1200, 500, 2500, 800, 1500]

print(calculate_total(prices))
print(find_max_price(prices))
print(find_min_price(prices))
print(filter_expensive(prices))

# Exercise 4

employees = {
    101: {"name": "Rahul", "salary": 30000, "department": "IT"},
    102: {"name": "Amit", "salary": 40000, "department": "HR"},
    103: {"name": "Priya", "salary": 35000, "department": "IT"}
}


for employee_id in employees:
    print(employees[employee_id]['name'])

for employee_id in employees:
    if employees[employee_id]['department'] == "IT":
        print(employees[employee_id])

total_salary = 0      
for employee_id in employees:
    total_salary += employees[employee_id]['salary']
print(total_salary)

employees[102]['salary'] = 45000

user_id = int(input("Enter employee id: "))

if user_id not in employees:
    print("Employee id not found")
else:
    print(employees[user_id])

# Exercise 5

sap_users = {101, 102, 103, 104, 105}
python_users = {103, 104, 105, 106, 107}

unique_users = sap_users | python_users
print(unique_users)

common_users = sap_users & python_users
print(common_users)

only_sap_users = sap_users - python_users
print(only_sap_users)

only_python_users = python_users - sap_users
print(only_python_users)

# Mini Project – Inventory Management System

products = {
    101: {
        "name": "Laptop",
        "price": 55000,
        "quantity": 5,
        "category": "Electronics"
    },
    102: {
        "name": "Mouse",
        "price": 500,
        "quantity": 10,
        "category": "Accessories"
    },
    103: {
        "name": "Keyboard",
        "price": 1200,
        "quantity": 0,
        "category": "Accessories"
    }
}


def display(products):

    print("========== Product Display ==========")

    for product_id in products:
        name = products[product_id]['name']
        price = products[product_id]['price']
        quantity = products[product_id]['quantity']
        category = products[product_id]['category']

        print(f"\nProduct ID: {product_id}\nName: {name}\nPrice: {price}\nQuantity: {quantity}\nCategory: {category}\n")
    
def search_product(product_id):
    if product_id not in products:
        print("Product ID not found.")
    else:
        name = products[product_id]['name']
        price = products[product_id]['price']
        quantity = products[product_id]['quantity']
        category = products[product_id]['category']
        print(f"\nProduct ID: {product_id}\nName: {name}\nPrice: {price}\nQuantity: {quantity}\nCategory: {category}\n")

def add_product(product_id):

    while product_id in products:
        print("Product ID already exists. Enter new product id.")
        product_id = int(input("Enter Product ID: "))
    
    products[product_id] = dict()
    products[product_id]['name'] = input("Enter the name of the product: ")

    products[product_id]['price'] = int(input("Enter the price of the product: "))

    while products[product_id]['price'] < 0:
        print("Enter the positive price of the product.")
        products[product_id]['price'] = int(input("Enter the price of the product: "))

    products[product_id]['quantity'] = int(input("Enter the stock quantity of the prodcut: "))

    while products[product_id]['quantity'] < 0:
        print("Stock quantity can't be negative.")
        products[product_id]['quantity'] = int(input("Enter the stock quantity of the product: "))

    products[product_id]['category'] = input("Enter the category of the product: ")

    print(f"New product has been successfully added.Here is the details mention below: ")
    search_product(product_id)

def change_quantity():

    try:
        product_id = int(input("Enter the product id: "))

        while product_id not in products:
            print("Product id not found. Enter the present product id.")
            product_id = int(input("Enter the product id: "))
        
        new_quantity = int(input(f"Enter new quantity of product id {product_id}: "))

        while new_quantity < 0:
            print("Enter new quantity in positive number.")
            new_quantity = int(input(f"Enter new quantity of product id {product_id}: "))
        
        products[product_id]['quantity'] = new_quantity
        print(f"Product quantity of the product id {product_id} has been changed successfully\n")
        print(products[product_id])
    except ValueError:
        print("Invalid literal for int() with base 10. Enter in the correct format.\n")

def delete_product():

    try:
        product_id = int(input("Enter the product id u want to delete: "))
        while product_id not in products:
            print(f"Product ID {product_id} does not found in Products list. Kindly enter the correct product id.")
            product_id = int(input("Enter the product id u want to delete: "))

        del products[product_id]

        print(f"Product ID {product_id} has been successfully deleted.\n")
        
    except ValueError:
        print("Invalid literal for int() with base 10. Enter in the correct format.\n")


def total_inventory_value(products):
    total = 0

    for product_id in products:
        total += products[product_id]['price'] * products[product_id]['quantity']


    return total

def low_stock_products(products):
    low_stock_id = []

    for product_id in products:
        if products[product_id]['quantity'] <= 5:
            low_stock_id.append(product_id)

    if len(low_stock_id) == 0:
        print("There is zero low stock products in the inventory.\n")
    else:
        print(f"There are {len(low_stock_id)} low stock products in the inventory.\nPlease find the below product details:- ")

        for product_id in low_stock_id:
            search_product(product_id)

def inventory_report(products):
    total_products = len((products))
    total_units = 0
    total_value = total_inventory_value(products)
    out_of_stock = 0

    for product_id in products:
        if products[product_id]['quantity'] == 0:
            out_of_stock += 1
        
        total_units += products[product_id]['quantity']

    print(f"Total products in the inventory: {total_products}\nTotal units in the inventory: {total_units}\nTotal inventory value of all the products: ₹{total_value}\nOut of Stock product count: {out_of_stock}\n")


var = True

while var:
    print("========== INVENTORY MANAGEMENT ==========")
    print("1. Display all products")
    print("2. Search product")
    print("3. Add new product")
    print("4. Update product quantity")
    print("5. Delete product")
    print("6. Calculate total inventory value")
    print("7. Show low-stock products")
    print("8. Show inventory report")
    print("9. Exit")

    try:
        user_choice = int(input("Enter your choice from above mention options: "))

        if user_choice == 1:
            display(products)
            
        elif user_choice == 2:
            try:
                search_id = int(input("Enter Product ID: "))
                search_product(search_id)
                
            except ValueError:
                print("Invalid literal for int() with base 10. Enter in the correct format.\n")
                
        elif user_choice == 3:
            try:
                new_id = int(input("Enter Product ID: "))
                add_product(new_id)
                
            except ValueError:
                print("Invalid literal for int() with base 10. Enter in the correct format.\n")

        elif user_choice == 4:
            change_quantity() 

        elif user_choice == 5:
            delete_product()

        elif user_choice == 6:
            total = total_inventory_value(products)
            print(f"Total inventory value of all the products is ₹{total}\n")
            
        elif user_choice == 7:
            low_stock_products(products)
            
        elif user_choice == 8:
            inventory_report(products) 

        elif user_choice == 9:
            print("Exiting the inventory management")
            var = False
        else:
            print("Choice correct option from above mentions")

    except ValueError:
        print("Invalid literal for int() with base 10. Enter choice in correct format.")





