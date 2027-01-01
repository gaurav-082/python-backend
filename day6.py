# Exercise 1

employee = {
    "name": "Gaurav",
    "department": "IT",
    "salary": 26500,
    "designation": "GET"
}

print(employee['name'], employee['salary'])

print(employee.keys())
print(employee.values())

for key, value in employee.items():
    print(f"Key: {key} | Value: {value}")

print(employee.get('location',"Not provided"))

# Exercise 2

employee = {
    "name": "Gaurav",
    "department": "IT",
    "salary": 26500
}

employee["location"] = 'Gurugram'

employee.update({'salary': 30000, "department": "SAP IT & Development"})

print(employee)


# Exercise 3

employee = {
    "name": "Gaurav",
    "department": "IT",
    "salary": 26500,
    "location": "Gurugram"
}

location = employee.pop("location")
print(location)

del employee['department']

print(employee)

# Exercise 4

product = {
    "name": "Laptop",
    "price": 50000,
    "stock": 3
}

for key, value in product.items():
    print(key, value)

inventory_value = product['price'] * product['stock']
print(inventory_value)

product["category"] = "Electronics"

product['stock'] = 5

print(product['price'] * product['stock'])

# Exercise 5

employees = {
    101: {"name": "Gaurav", "department": "IT", "salary": 26500},
    102: {"name": "Aman", "department": "HR", "salary": 30000},
    103: {"name": "Neha", "department": "Finance", "salary": 35000}
}

print(employees[101]['name'])
print(employees[103]['salary'])

for id in employees.keys():
    print(employees[id]['name'] + employees[id]['department'])



employees[102]['salary'] = 32000

employees[104] = {"name": "Rohit", "department": "IT", "salary": 28547}

print(employees)

# Exercise 6

products = [
    {"id": 1, "name": "Laptop", "price": 50000, "stock": 3},
    {"id": 2, "name": "Mouse", "price": 500, "stock": 10},
    {"id": 3, "name": "Monitor", "price": 12000, "stock": 2}
]

for product in products:
    print(product['name'])

for product in products:
    if product['price'] > 10000:
        print(product)

for product in products:
    if product['id'] == 2:
        product['price'] = 600

total_inventory = 0

for product in products:
    total_inventory += product['price'] * product['stock']

print(total_inventory)

zero_stock = 0
for product in products:
    if product['stock'] == 0:
        zero_stock += 1

print(zero_stock)

# Exercise 7

python_students = {"Gaurav", "Aman", "Neha", "Rohit"}
sql_students = {"Aman", "Neha", "Priya", "Karan"}

print(python_students | sql_students)

print(python_students & sql_students)

print(python_students - sql_students)

python_students.add("Rahul")

python_students.remove("Rohit")

# Exercise 8

employee = {
    "name": "Gaurav",
    "department": "IT",
    "salary": 26500
}

print(employee.get("location", "Not Provided"))

# Mini Project: Employee Directory


def employee_list(employees):

    print("---------- EMPLOYEE LIST ----------")

    for employee_id in employees:

        name = employees[employee_id]['name']
        department = employees[employee_id]['department']
        salary = employees[employee_id]['salary']

        print(f"\nEmployee ID: {employee_id}\nName: {name}\nDepartment: {department}\nSalary: ₹{salary}")

def search_employee():

    employee_id = int(input("Enter Employee ID: "))

    if employee_id not in employees:
        print("Employee not found.")

    else:

        print("\n---------- EMPLOYEE DETAILS ----------")

        
        name = employees[employee_id]['name']
        department = employees[employee_id]['department']
        salary = employees[employee_id]['salary']

        print(f"\nEmployee ID: {employee_id}\nName: {name}\nDepartment: {department}\nSalary: ₹{salary}")


def add_employee():

    employee_id = int(input("Enter Employee ID: "))
    if employee_id in employees:
        print("Employee already exists.")
    else:

        name = input("Enter Name: ")
        department = input("Enter Department: ")
        salary = int(input("Enter Salary: "))

        employees[employee_id] = {"name": name, "department": department, "salary": salary}

        print("Employee added successfully!")


def update_salary():

    employee_id  = int(input("Enter Employee ID: "))

    if employee_id not in employees:
        print("Employee not found.")
    else:
        new_salary = int(input("Enter New Salary: "))

        employees[employee_id]['salary'] = new_salary

        print("Salary updated successfully")


def sum_salary():

    print("---------- SALARY SUMMARY ----------")

    total_salary = 0
    for employee_id in employees:
        total_salary += employees[employee_id]['salary']

    print(f"\nTotal Employees: {len(employees)}\nTotal Monthly Salary Expense: ₹{total_salary}")



employees = {
    101: {"name": "Gaurav", "department": "IT", "salary": 26500},
    102: {"name": "Aman", "department": "HR", "salary": 30000},
    103: {"name": "Neha", "department": "Finance", "salary": 35000}
}

def greet_exit():

    print("\nExiting Employee Directory...\nThank you!")


choice = True

while choice:

    print("========== EMPLOYEE DIRECTORY ==========")

    print("1. Display all employees")
    print("2. Search employee")
    print("3. Add employee")
    print("4. Update employee salary")
    print("5. Total salary expense")
    print("6. Exit")

    try:
        
        user_choice = int(input("Enter your choice: "))

        if user_choice not in range(1,7):
            print("Invalid choice. Please select 1–6.")

        else:

            if user_choice == 1:
                employee_list(employees)
                print()
            elif user_choice == 2:
                search_employee()
                print()
            elif user_choice == 3:
                add_employee()
                print()
            elif user_choice == 4:
                update_salary()
                print()
            elif user_choice == 5:
                sum_salary()
                print()
            else:
                greet_exit()
                choice = False

    except ValueError:
        print("Write correct choice")




    













