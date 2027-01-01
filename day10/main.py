# Exercise 1

import calculator

print(calculator.add(20,10))
print(calculator.subtract(20,10))
print(calculator.multiply(20,10))
print(calculator.divide(20,10))
print(calculator.divide(20,0))

# Exercise 2

from calculator import add, multiply

print(add(20,10))
print(multiply(20,10))

# Exercise 3

from employee import calculate_annual_salary, calculate_bonus, calculate_total_salary

monthly_salary = int(input("Monthly Salary: "))
bonus_percentage = int(input("Bonus Percentage: "))

print(f"Annual Salary: ₹{calculate_annual_salary(monthly_salary)}")
print(f"Annual Bonus: ₹{calculate_bonus(monthly_salary, bonus_percentage)}")
print(f"Total Annual Salary: ₹{calculate_total_salary(monthly_salary, bonus_percentage)}")

# Exercise 4

import calculator
print(add(10,20))

# NameError as add name is not defined in the main.py file 

# Exercise 5

import math

try:
    num = int(input("Enter a number: "))
    if num >= 0:
        print(math.sqrt(num))
        print(math.factorial(num))
    print(math.ceil(num))
    print(math.floor(num))
except ValueError:
    print("Enter invalid input")


# Exercise 6

import random

comp_guess = random.randint(1,100)
print(comp_guess)

attempt = 0
var = True
while var:
    try:
        user_guess = int(input("Guess the number: "))

        attempt += 1
        if comp_guess == user_guess:
            print("Correct Guess !")
            print(f"Total Attempts: {attempt}")
            var = False
        elif comp_guess > user_guess:
            print("Too Low")
        elif comp_guess < user_guess:
            print("Too High")
    except ValueError:
        print("Invalid input! Guess again")
    
# Exercise 7

from datetime import datetime

current_time = datetime.now()


print(current_time.date())
print(current_time.time())

print(current_time.year)
print(current_time.month)
print(current_time.day)

print(current_time.strftime("%d-%m-%Y"))

# Exercise 8

from employee import calculate_monthly_bonus

monthly_salary = int(input("Monthly Salary: "))
bonus_percentage = int(input("Bonus Percentage: "))

print(f"Monthly Bonus: {calculate_monthly_bonus(monthly_salary, bonus_percentage)}")

# Exercise 9

import os 

print(os.getcwd())
print(os.listdir())
print(os.path.exists("day10"))
print(os.path.exists("day10/main.py"))


# Exercise 10


from employee_management import (
    get_employee_details,
    calculate_annual_salary,
    calculate_annual_bonus,
    calculate_total_annual_salary
)

# Employee Details
name = input("Employee Name: ").strip()
employee_id = input("Employee ID: ").strip()

# Validate employee details
if not name or not employee_id:
    print("Error: Employee name and ID cannot be empty.")

else:
    try:
        monthly_salary = float(input("Monthly Salary: "))
        bonus_percentage = float(input("Bonus Percentage: "))

        if monthly_salary <= 0:
            print("Error: Salary must be greater than zero.")

        elif bonus_percentage < 0:
            print("Error: Bonus percentage cannot be negative.")

        else:
            # Get employee details
            employee = get_employee_details(name, employee_id)

            # Calculate salary
            annual_salary = calculate_annual_salary(monthly_salary)
            annual_bonus = calculate_annual_bonus(
                monthly_salary, bonus_percentage
            )
            total_salary = calculate_total_annual_salary(
                monthly_salary, bonus_percentage
            )

            # Display Employee Salary Report
            print("\n========== EMPLOYEE SALARY REPORT ==========")
            print(f"Employee Name       : {employee['employee_name']}")
            print(f"Employee ID         : {employee['employee_id']}")
            print(f"Monthly Salary      : ₹{monthly_salary:,.2f}")
            print(f"Annual Salary       : ₹{annual_salary:,.2f}")
            print(f"Bonus Percentage    : {bonus_percentage}%")
            print(f"Annual Bonus        : ₹{annual_bonus:,.2f}")
            print("---------------------------------------------")
            print(f"Total Annual Salary : ₹{total_salary:,.2f}")
            print("=============================================")

    except ValueError:
        print("Error: Please enter valid numeric values for salary and bonus.")


# for project


from employee_management import (
    add_employee,
    view_employees,
    search_employee,
    generate_salary_report
)


def main():

    employees = []

    while True:

        print("\n====================================")
        print("     EMPLOYEE SALARY MANAGEMENT")
        print("====================================")

        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Generate Salary Report")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        # Option 1: Add Employee
        if choice == "1":

            name = input("Employee Name: ").strip()
            employee_id = input("Employee ID: ").strip()

            if not name or not employee_id:
                print("Error: Name and Employee ID cannot be empty.")
                continue

            try:
                monthly_salary = float(input("Monthly Salary: "))
                bonus_percentage = float(input("Bonus Percentage: "))

                if monthly_salary <= 0:
                    print("Error: Salary must be greater than zero.")

                elif bonus_percentage < 0:
                    print("Error: Bonus cannot be negative.")

                else:
                    add_employee(
                        employees,
                        name,
                        employee_id,
                        monthly_salary,
                        bonus_percentage
                    )

            except ValueError:
                print("Error: Please enter valid numeric values.")

        # Option 2: View All Employees
        elif choice == "2":

            view_employees(employees)

        # Option 3: Search Employee
        elif choice == "3":

            employee_id = input("Enter Employee ID: ").strip()

            employee = search_employee(employees, employee_id)

            if employee:
                print("\nEmployee Found!")
                print(f"Employee ID: {employee['employee_id']}")
                print(f"Name: {employee['name']}")
                print(f"Monthly Salary: ₹{employee['monthly_salary']:,.2f}")
                print(f"Bonus: {employee['bonus_percentage']}%")

            else:
                print("Employee not found.")

        # Option 4: Generate Salary Report
        elif choice == "4":

            employee_id = input("Enter Employee ID: ").strip()

            employee = search_employee(employees, employee_id)

            if employee:
                generate_salary_report(employee)

            else:
                print("Employee not found.")

        # Option 5: Exit
        elif choice == "5":

            print("Thank you for using Employee Salary Management System!")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()














