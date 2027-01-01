# Exercise 1

value = int(input("Enter the value : "))

if value > 0 :
    print("Positive")
elif value == 0 :
    print("Zero")
else:
    print("Negative")

# Exercise 2

num = int(input("Enter the number : "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Exercise 3

stock_quantity = int(input("Enter the stock quantity : "))

if stock_quantity == 0:
    print("Out of stock")
elif stock_quantity > 0 and stock_quantity <= 5:
    print("Low stock")
elif stock_quantity > 5:
    print("Stock sufficient")
else:
    print("Enter the valid stock quantity")

# Exercise 4

username = input("Enter the username : ")
password = input("Enter the password : ")

correct_username = "admin"
correct_password = "python123"

if username == correct_username and password == correct_password:
    print("Login successful")
else:
    print("Invalid username or password")

# Exercise 5

purchased_amount = float(input("Enter purchase amount: "))

if purchased_amount < 0:
    print("Invalid amount")
elif purchased_amount >= 5000:
    discount_amount = purchased_amount * 0.10
    print(f"Discount: ₹{discount_amount:.2f}")
    print(f"Final amount: ₹{purchased_amount - discount_amount:.2f}")
elif purchased_amount >= 2000:
    discount_amount = purchased_amount * 0.05
    print(f"Discount: ₹{discount_amount:.2f}")
    print(f"Final amount: ₹{purchased_amount - discount_amount:.2f}")
else:
    print("Discount: ₹0.00")
    print(f"Final amount: ₹{purchased_amount:.2f}")

# Exercise 6

stock_value = 7000

if stock_value >= 5000:
    print("Eligible for 10% discount")
elif stock_value >= 2000:
    print("Eligible for 5% discount")
else:
    print("No discount")

# Product Eligibility Checker

price = float(input("Enter the product price: "))
stock = int(input("Enter the stock quantity: "))
is_active = input("Enter active status (True/False): ").strip().lower()

if price < 0 or stock < 0:
    print("Invalid data")

elif is_active == "false":
    print("Product is inactive")

elif is_active == "true":
    if stock == 0:
        print("Out of stock")
    else:
        print("Product is available")

    if price >= 5000:
        print("Premium product")

else:
    print("Invalid status")







