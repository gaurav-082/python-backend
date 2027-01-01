from day17.database import (
    get_all_employee_reports,
    get_department_employees,
    get_department_employee_count,
    get_department_average_salary,
    get_above_average_salary_employees,
    get_empty_departments,
    get_employee_salary_categories
)


def display_menu():

    print("\n========== EMPLOYEE DEPARTMENT REPORTING SYSTEM ==========")
    print("1. View All Employees with Departments")
    print("2. View Employees by Department")
    print("3. Department-wise Employee Count")
    print("4. Department-wise Average Salary")
    print("5. Employees Earning Above Average Salary")
    print("6. View Departments Without Employees")
    print("7. View Employee Salary Categories")
    print("8. Exit")

def display_employee(employee):

    name, employee_id, salary, experience, department_id, department_name = employee
    print(f"ID: {employee_id}")
    print(f"Name: {name}")
    print(f"Department ID: {department_id}")
    print(f"Department Name: {department_name}")
    print(f"Salary: ₹{salary:.2f}")
    print(f"Experience: {experience} years")
    print("-" * 40)

def main():

    while True:
        display_menu()

        try:
            user_choice = int(input("Enter your choice: "))

            if user_choice == 8:
                print("Exiting Employee department reporting system")
                break

            elif user_choice in range(1,8):

                if user_choice == 1:
                    data = get_all_employee_reports()

                    if not data:
                        print("There is no employee data in the database")
                    else:
                        for employee in data:
                            display_employee(employee)

                elif user_choice == 2:
                    department = input("Enter the department name: ").strip()
                    employee_data = get_department_employees(department)

                    if not employee_data:
                        print(f"There is no employee in department {department}.")
                    else:
                        for employee in employee_data:
                            display_employee(employee)  

                elif user_choice == 3:

                    department_wise_count = get_department_employee_count()

                    if not department_wise_count:
                        print("There is no data.")
                    else:

                        for department_data in department_wise_count:
                            department_name, total_employees = department_data
                            print(f"Department Name: {department_name}")
                            print(f"Total Employees: {total_employees}")
                            print("-"*30)

                elif user_choice == 4:

                    department_wise_avg_salary = get_department_average_salary()

                    if not department_wise_avg_salary:
                        print("There is no data.")
                    else:

                        for department_data in department_wise_avg_salary:
                            department_name, avg_salary = department_data
                            print(f"Department Name: {department_name}")
                            if avg_salary is None:
                                print(f"There is no employee in this department")
                            else:
                                print(f"Average Salary: ₹{avg_salary:.2f}")   
                            print("-"*30)

                elif user_choice == 5:

                    employees = get_above_average_salary_employees()

                    if not employees:
                        print("There is no employee having salary above than the company average salary.")
                    else:
                        print("Employees Name: \n")
                        for employee in employees:
                            name = employee[0]
                            print(name)
                        print("-"*30)

                elif user_choice == 6:
                    department_names = get_empty_departments()

                    if not department_names:
                        print("There is no empty department in the company")
                    else:
                        print("Empty departments name: \n")

                        for department in department_names:
                            name = department[0]
                            print(name)
                        print("-"*30)

                elif user_choice == 7:

                    data = get_employee_salary_categories()

                    if not data:
                        print("There is no record in the database")
                    else:
                        for employee_data in data:
                            name, salary, salary_category = employee_data
                            print(f"Employee Name: {name}")
                            print(f"Salary: ₹{salary:.2f}")
                            print(f"Salary Category: {salary_category}")
                            print("-"*40)

            else:
                print("Enter valid choice between 1 to 8")

        except ValueError:
            print("Invalid input. Please enter a number.")        


if __name__ == "__main__":
    main()