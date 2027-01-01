from day16.database import (
    create_table,
    add_employee,
    get_all_employees,
    get_employee_by_id,
    update_employee,
    delete_employee,
    get_department_employees,
    get_employee_statistics
)


def display_menu():

    print("\n========== EMPLOYEE DATABASE MANAGEMENT SYSTEM ==========")

    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee by ID")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. View Employees by Department")
    print("7. Employee Statistics")
    print("8. Exit")


def display_employee(employee):

    employee_id, name, department, salary, experience = employee

    print(f"ID: {employee_id}")
    print(f"Name: {name}")
    print(f"Department: {department}")
    print(f"Salary: ₹{salary:.2f}")
    print(f"Experience: {experience} years")
    print("-" * 40)  

def main():
    create_table()

    while True:
        display_menu()

        try:
            user_choice = int(input("Enter your choice: "))

            if user_choice == 8:
                print("Exiting Employee Management System.")
                break

            elif user_choice in range(1, 8):
                if user_choice == 1:
                    employee_id = int(input("Enter the employee id: "))
                    name = input("Enter employee name: ")
                    department = input("Enter department name: ")
                    salary = float(input("Enter the salary: "))
                    experience = int(input("Enter the experience: "))
                    add_employee(employee_id, name, department, salary, experience)

                elif user_choice == 2:

                    employees = get_all_employees()

                    if not employees:
                        print("No employee found")
                    else:
                        for employee in employees:
                            display_employee(employee)
                        
                elif user_choice == 3:
                    employee_id = int(input("Enter the employee id: "))
                    employee = get_employee_by_id(employee_id)

                    if employee is None:
                        print("Employee not found.")
                    else:
                        display_employee(employee)
            
                elif user_choice == 4:
                    employee_id = int(input("Enter the employee id: "))
                    update_employee(employee_id)

                elif user_choice == 5:
                    employee_id = int(input("Enter the employee id: "))
                    delete_employee(employee_id)
                
                elif user_choice == 6:
                    department = input("Enter the department: ")
                    data = get_department_employees(department)

                    if not data:
                        print(f"There is no employee in {department} department.")
                    else:
                        for employee in data:
                            display_employee(employee)

                elif user_choice == 7:

                    statistics = get_employee_statistics()

                    if statistics is None:
                        print("Unable to retreive employee statistics.")

                    else:
                        overall_data, department_wise_count, department_wise_average_salary = statistics

                        total_employee, total_salary, average_salary, max_salary, min_salary = overall_data
                        print("\n========== OVERALL STATISTICS ==========")

                        print(f"Total Employees: {total_employee}")

                        if total_employee == 0:
                            print("No employee records available.")
                        else:
                            print(f"Total Salary: ₹{total_salary:.2f}")
                            print(f"Average Salary: ₹{average_salary:.2f}")
                            print(f"Maximum Salary: ₹{max_salary:.2f}")
                            print(f"Minimum Salary: ₹{min_salary:.2f}")

                        print("\n========== DEPARTMENT-WISE EMPLOYEE COUNT ==========")

                        if not department_wise_count:
                            print("No department data available")
                        else:
                            for data in department_wise_count:
                                department, employee_count = data
                                print(f"Department: {department}")
                                print(f"Employee count: {employee_count}")
                                print("-"*40)
                        print("\n========== DEPARTMENT-WISE AVERAGE SALARY ==========")

                        if not department_wise_average_salary:
                            print("No department data available")
                        else:
                            for data in department_wise_average_salary:
                                department, average_salary = data
                                print(f"Department: {department}")
                                print(f"Average Salary: ₹{average_salary:.2f}")
                                print("-"*40)


            else:
                print("Enter a valid choice between 1 and 8.")

        except ValueError:
            print("Invalid input. Please enter a number.")

if __name__ == "__main__":
    main()