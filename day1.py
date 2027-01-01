# Exercise 1

product_name = "Laptop"
price = 42000.20
stock_quantity = 12
is_available = True
print(f"Product name is {product_name} and its data type is {type(product_name)}.")
print(f"Price of the prduct is {price:.2f} and its data type is {type(price)}.")
print(f"Stock quantity of prodcut is {stock_quantity} and its data type is {type(stock_quantity)}.")
print(f"Product's availibity is {is_available} and its data type is {type(is_available)}.")

# Exercise 2

product_name = input("Enter the product name : ")
price = int(input("Enter the price of the product : "))
stock = int(input("Enter the stcok quantity of the product : "))
inventory  = price * stock
print(f"Product name is {product_name}, its price is {price} and its stock quantity is {stock}.")
print(f"Total inventory is {inventory}.")

# Exercise 3

value1 = int(input("Enter first value : "))
value2 = int(input("Enter second value : "))
try:
    print(f"Sum of two integer is {value1 + value2}")
    print(f"Difference of two integers is {value1 - value2}")
    print(f"Product of two integers is {value1 * value2}")
    print(f"Division of two integer is {value1 / value2}")
    print(f"Floor division od two integers is {value1 // value2}")
    print(f"Remainder of two integers is {value1 % value2}")
except ZeroDivisionError:
    print("division by zero")

# Exercise 4

user_name = input("Enter your name: ")
user_age = int(input("What is your age : "))
print(f"Hello {user_name}! Your age is {user_age} years old.")

# Exercise 5

try:
    price = input("Enter the price of Redmi Note Pro 13 : ")
    price = int(price)
    print(price)
except ValueError:
    print("Invalid input for conversion")

# Exercise 6

product_price = "1500"
delivery_charge = 100
# total_price = product_price + delivery_charge
# print(total_price)

# In the above code error is TypeError as we are adding string with integer value which is wrong. Correct code is mention below

product_price = "1500"
delivery_charge = 100
total_price = int(product_price) + delivery_charge
print(total_price)

# Product Inventory Calculator

product_name = input("Enter product name: ")

try:
    product_price = int(input("Enter product price: "))
    product_stock_quantity = int(input("Enter stock quantity: "))
except ValueError:
    print("Invalid input from the user. Please enter in the correct format.")

else:
    total_inventory = product_price * product_stock_quantity

    print(f"Product: {product_name}")
    print(f"Price: {product_price}")
    print(f"Quantity: {product_stock_quantity}")
    print(f"Inventory Value: {total_inventory}")