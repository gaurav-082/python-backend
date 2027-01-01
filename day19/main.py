from day19.database import Base, engine

from day19.models import Employee

from day19.operations import(
    add_employee,
    get_all_employees,
    get_employee_by_id,
    update_employee,
    delete_employee,
    get_department_employees,
    get_above_average_salary_employees
)

Base.metadata.create_all(engine)

def display_employee(employee):

    print(f"Employee ID: {employee.employee_id}")
    print(f"Employee Name: {employee.name}")
    print(f"Department: {employee.department}")
    print(f"Salary: ₹{employee.salary:.2f}")
    print(f"Experience: {employee.experience}")
    print("-"*30)

def display_menu():

    print("========== EMPLOYEE MANAGEMENT SYSTEM ==========\n")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee by ID")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. View Employees by Department")
    print("7. View Employees Above Average Salary")
    print("8. Exit")


def main():

    while True:
        display_menu()

        try:
            user_choice = int(input("Enter your choice: "))

            if user_choice == 8:
                print("We are exiting the Employee Management System.")
                break

            elif user_choice in range(1,8):

                if user_choice == 1:
                    add_employee()

                elif user_choice == 2:

                    employees = get_all_employees()

                    if not employees:
                        print("There is no employee in database")

                    else:

                        for employee in employees:
                            display_employee(employee)

                elif user_choice == 3:
                    try:
                        employee_id = int(input("Enter the Employee Id: "))

                        if employee_id <=0:
                            print("Employee ID must be positive.")

                        else:
                            employee = get_employee_by_id(employee_id)

                            if not employee:
                                print("Employee Id does not exist.")
                    
                            else:
                                display_employee(employee)

                    except ValueError as error:
                        print("Enter the value in the correct format.")

                elif user_choice == 4:
                    update_employee()

                elif user_choice == 5:
                    delete_employee()

                elif user_choice == 6:

                    department = input("Enter the department: ").strip()

                    if not department:
                        print("Department choice cannot be empty")
        
                    else:

                        employees = get_department_employees(department)

                        if not employees:
                            print("There is no data for department ",department)

                        else:

                            for employee in employees:
                                display_employee(employee)

                elif user_choice == 7:

                    employees = get_above_average_salary_employees()

                    if not employees:
                        print("There is no employee data in database having their salary above average.")

                    else:
                        for employee in employees:
                            display_employee(employee)
                    
            else:
                print("Enter the value from the mentioned option.")

        except ValueError as error:
            print("Please enter the value in the correct format.")



if __name__ == "__main__":
    main()
