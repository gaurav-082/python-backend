# For exercise 10
def get_employee_details(name , employee_id):

    employee = {"employee_name": name, "employee_id": employee_id}

    return employee

# For the project

def add_employee(employees, name, employee_id, monthly_salary, bonus_percentage):

    # Check duplicate employee ID
    for employee in employees:
        if employee["employee_id"] == employee_id:
            print("Error: Employee ID already exists.")
            return

    # Create employee dictionary
    employee = {
        "employee_id": employee_id,
        "name": name,
        "monthly_salary": monthly_salary,
        "bonus_percentage": bonus_percentage
    }

    employees.append(employee)

    print("Employee added successfully!")


def view_employees(employees):

    if not employees:
        print("No employees found.")
        return

    print("\n========== EMPLOYEE LIST ==========")

    for employee in employees:
        print(f"Employee ID: {employee['employee_id']}")
        print(f"Name: {employee['name']}")
        print(f"Monthly Salary: ₹{employee['monthly_salary']:,.2f}")
        print(f"Bonus: {employee['bonus_percentage']}%")
        print("-----------------------------------")


def search_employee(employees, employee_id):

    for employee in employees:
        if employee["employee_id"] == employee_id:
            return employee

    return None