# Exercise 1

class Student:
    pass

student1 = Student()
student1.name = "Gaurav Kumar"
student1.roll_number = 101
student1.course = "B.Tech CSE"

print(f"Student Name: {student1.name}")
print(f"Roll Number: {student1.roll_number}")
print(f"Course: {student1.course}")

# Exercise 2

class Product:

    def __init__(self, product_name, product_id, price, quantity):
        self.product_name = product_name
        self.product_id = product_id
        self.price = price
        self.quantity = quantity

product1 = Product("Laptop","101",55000,5)
product2 = Product("Mouse","102",500,10)

print(f"Product: {product1.product_name}")
print(f"Product ID: {product1.product_id}")
print(f"Price: ₹{product1.price}")
print(f"Quantity: {product1.quantity}")
print()
print(f"Product: {product2.product_name}")
print(f"Product ID: {product2.product_id}")
print(f"Price: ₹{product2.price}")
print(f"Quantity: {product2.quantity}")

# Exercise 3

class Employee:
    def __init__(self, name, employee_id, monthly_salary):
        self.name = name
        self.employee_id = employee_id
        self.monthly_salary = monthly_salary

    def display_details(self):
        print(f"Employee Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Monthly Salary: {self.monthly_salary}")

    def calculate_annual_salary(self):
        return self.monthly_salary * 12
    def calculate_bonus(self, percentage):
        return self.calculate_annual_salary() * percentage / 100


employee1 = Employee("Gaurav", "101",26500)

employee1.display_details()
print(f"Annual Salary: ₹{employee1.calculate_annual_salary()}")
print(f"Annual Bonus: ₹{employee1.calculate_bonus(10)}")

# Exercise 4

class Employee:
    company_name = "H.G Infra"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

employee1 = Employee("Gaurav Kumar", 26500)
employee2 = Employee("Rohit Sharma", 28547)

print(employee1.company_name)
print(employee2.company_name)

print(employee1.name)
print(employee2.name)

print(employee1.salary)
print(employee2.salary)

employee2.salary = 28671
print(employee1.salary)
print(employee2.salary)

# Exercise 5

class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"Product: {self.name} | Price: ₹{self.price} | Quantity: {self.quantity}"


product1 = Product("Laptop", 55000, 5)
print(product1)

# Exercise 6 (Debugging)

class Employee:

    def __init__(self, name, salary):

        self.name = name
        self.salary = salary

    def calculate_annual_salary(self):

        return self.salary * 12


employee1 = Employee("Gaurav", 26500)

print(employee1.name)
print(employee1.calculate_annual_salary())

# Exercise Project

class BankAccount:

    def __init__(self, account_holder, account_number, balance):

        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def display_account_details(self):

        print(f"Account Holder: {self.account_holder}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance Amount: ₹{self.balance:,.2f}")

    def deposit(self, amount):

        if amount <= 0:
            print("Amount must be greater than zero")

        else:
            self.balance += amount
            print(f"Updated Balance: ₹{self.balance:,.2f}")

    def withdraw(self, amount):

        if amount <= 0:
            print("Amount must be greater than zero")

        elif amount > self.balance:
            print("Insufficient balance")

        else:
            self.balance -= amount
            print(f"Updated Balance: ₹{self.balance:,.2f}")

    def check_balance(self):

        return self.balance


account1 = BankAccount("Gaurav", "100101", 10000)

while True:

    print("\n=================================")
    print("BANK ACCOUNT SYSTEM".center(34))
    print("=================================")

    print("1. Display Account Details")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    try:
        user_choice = int(input("\nEnter your choice: "))

        if user_choice == 1:

            account1.display_account_details()

        elif user_choice == 2:

            amount = float(input("Enter deposit amount: ₹"))
            account1.deposit(amount)

        elif user_choice == 3:

            amount = float(input("Enter withdrawal amount: ₹"))
            account1.withdraw(amount)

        elif user_choice == 4:

            print(f"Current Balance: ₹{account1.check_balance():,.2f}")

        elif user_choice == 5:

            print("Thank you for using Bank Account System!")
            break

        else:
            print("Invalid choice. Select 1 to 5.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")







