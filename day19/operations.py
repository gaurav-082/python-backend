from day19.database import SessionLocal
from day19.models import Employee
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy import select, func

def add_employee():

    session = SessionLocal()

    try:
        employee_id = int(input("Enter Employee Id: "))
        name = input("Enter Employee Name: ").strip()
        department = input("Enter Department: ").strip()
        salary = float(input("Enter the salary: "))
        experience = int(input("Enter Experience year: "))

        if employee_id <=0:
            print("Employee Id must be postive")
            return
        if not (name and department):
            print("Name and Department must not be empty.")
            return 
        if salary <= 0:
            print("Employee Salary must be greater than zero.")
            return
        if experience < 0:
            print("Experience must be postive")
            return

        employee = Employee(
            employee_id = employee_id,
            name = name,
            department = department,
            salary = salary,
            experience = experience
        )

        session.add(employee)
        session.commit()
        print("Employee added successfully!")


    except ValueError as error:
        session.rollback()
        print("Please enter values in the correct format.")

    except IntegrityError as error:
        session.rollback()
        print("Employee ID already exists.")

    except Exception as error:
        session.rollback()
        print(f"Database error: {error}")
    finally:
        session.close()

def get_all_employees():

    session = SessionLocal()

    try:
        statement = select(Employee).order_by(Employee.employee_id)

        employees = session.scalars(statement).all()

        return employees

    except SQLAlchemyError as error:
        print(f"Database error: {error}")
        return []

    finally:
        session.close()

def get_employee_by_id(employee_id):

    session = SessionLocal()

    try:
        employee = session.get(Employee, employee_id)

        return employee

    except SQLAlchemyError as error:
        print(f"Database error: {error}")

    finally:
        session.close()

def update_employee():

    session = SessionLocal()

    try:
        employee_id = int(input("Enter Employee Id to update: "))

        employee = session.get(Employee, employee_id)

        if employee is None:
            print("Employee does not exist.")
            return
        
        print("\n1. Update Name")
        print("2. Update Department")
        print("3. Update Salary")
        print("4. Update Experience")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter new name: ").strip()

            if not name:
                print("Name cannot be empty")
                return
            employee.name = name

        elif choice == 2:
            department = input("Enter new department: ").strip()

            if not department:
                print("Department cannot be empty.")
                return
            employee.department = department

        elif choice == 3:
            salary = float(input("Enter new salary: "))

            if salary <= 0:
                print("Salary must be greater than zero.")
                return

            employee.salary = salary

        elif choice == 4:
            experience = int(input("Enter new experience: "))

            if experience < 0:
                print("Experience cannot be negative.")
                return

            employee.experience = experience

        else:
            print("Invalid choice.")
            return

        session.commit()

        print("Employee updated successfully!")

    except ValueError as error:
        session.rollback()
        print("Enter the values in the correct format.")

    except SQLAlchemyError as error:
        session.rollback()
        print(f"Database error: {error}")

    finally:
        session.close()

def delete_employee():

    session = SessionLocal()

    try:
        employee_id = int(input("Enter Employee ID to delete: "))

        employee = session.get(Employee, employee_id)

        if employee is None:
            print("Employee not found.")
            return

        confirmation = input(
            f"Are you sure you want to delete {employee.name}? (yes/no): "
        ).strip().lower()

        if confirmation != "yes":
            print("Deletion cancelled.")
            return

        session.delete(employee)
        session.commit()

        print("Employee deleted successfully!")

    except ValueError:
        session.rollback()
        print("Please enter a valid Employee ID.")

    except SQLAlchemyError as error:
        session.rollback()
        print(f"Database error: {error}")

    finally:
        session.close()

def get_department_employees(department):

    session = SessionLocal()

    try:
        statement = (
            select(Employee)
            .where(Employee.department == department)
            .order_by(Employee.employee_id)
        )

        employees = session.scalars(statement).all()

        return employees

    except SQLAlchemyError as error:
        print(f"Database error: {error}")
        return []

    finally:
        session.close()

def get_above_average_salary_employees():

    session = SessionLocal()

    try:
        average_salary = select(
            func.avg(Employee.salary)
        ).scalar_subquery()

        statement = (
            select(Employee)
            .where(Employee.salary > average_salary)
            .order_by(Employee.salary.desc())
        )

        employees = session.scalars(statement).all()

        return employees

    except SQLAlchemyError as error:
        print(f"Database error: {error}")
        return []

    finally:
        session.close()