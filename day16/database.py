import sqlite3
# connection = sqlite3.connect("day16/company2.db")
# cursor = connection.cursor()

# cursor.execute("""CREATE TABLE IF NOT EXISTS employees(
#     employee_id INTEGER PRIMARY KEY,
#     name TEXT NOT NULL,
#     department TEXT NOT NULL,
#     salary REAL NOT NULL,
#     experience INTEGER NOT NULL
# )
# """)

# connection.commit()


# user_data = [(101, 'Gaurav', 'IT', 26500, 1),
# (102, 'Rahul', 'HR', 30000, 2),
# (103, 'Amit', 'IT', 45000, 5),
# (104, 'Priya', 'Finance', 52000, 7),
# (105, 'Neha', 'HR', 40000, 4),
# (106, 'Karan', 'IT', 65000, 10)]


# try:
#     cursor.executemany("INSERT INTO employees VALUES (?, ?, ?,?, ?)", user_data)
#     connection.commit()

# except sqlite3.IntegrityError:
#     connection.rollback()
#     print("Some of the employee ids already exists.")


def connect_db():

    connection = sqlite3.connect("day16/company2.db")
    cursor = connection.cursor()

    return connection, cursor

def create_table():

    connection, cursor = connect_db()

    cursor.execute("""CREATE TABLE IF NOT EXISTS employees(
        employee_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        department TEXT NOT NULL,
        salary REAL NOT NULL,
        experience INTEGER NOT NULL
    )
    """)

    connection.commit()
    connection.close()

    print("Employees table created successfully.")

def add_employee(employee_id, name, department, salary, experience):

    
    # Validate name
    if not name.strip():
        print("Employee name cannot be empty.")
        return False
    
    # Validate department
    if not department.strip():
        print("Department cannot be empty.")
        return False

    # Validate salary
    if salary <= 0:
        print("Salary must be greater than zero.")
        return False

    # Validate experience
    if experience < 0:
        print("Experience cannot be negative.")
        return False

    connection, cursor = connect_db()

    try:
        cursor.execute(
            "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
            (employee_id, name.strip(), department.strip(), salary, experience)
        )

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        connection.rollback()
        print("This employee ID already exists.")
        return False

    except sqlite3.Error as error:
        connection.rollback()
        print("Database error:", error)
        return False

    finally:
        connection.close()

def get_all_employees():

    connection, cursor = connect_db()

    try:
        cursor.execute("SELECT * FROM employees")
        employees = cursor.fetchall()
        return employees

    except sqlite3.Error as error:
        print("Database error:", error)
        return []

    finally:
        connection.close()

def get_employee_by_id(employee_id):

    connection, cursor = connect_db()

    try:
        cursor.execute("SELECT * FROM employees WHERE employee_id = ?", (employee_id,))
        employee_data = cursor.fetchone()
        return employee_data
    except sqlite3.Error as error:
        print("Database error:", error)
        return None
    finally:
        connection.close()

def update_employee(employee_id):

    # First check whether employee exists
    employee = get_employee_by_id(employee_id)
    if employee is None:
        print("Employee not found.")
        return False

    updating_column = input("Enter the field to update (name/department/salary/experience):").strip().lower()

    # Allow only permitted column names
    allowed_columns  = ['name', 'department', 'salary', 'experience']

    if updating_column not in allowed_columns:
        print("Invalid field name.")
        return False

    updating_value = input("Enter the updated value: ").strip()

    # Validate the new value
    if updating_column == "name":
        if not updating_value:
            print("Employee name cannot be empty.")
            return False

    elif updating_column == "department":
        if not updating_value:
            print("Department cannot be empty.")
            return False

    elif updating_column == "salary":
        try:
            updating_value = float(updating_value)

            if updating_value <= 0:
                print("Salary must be greater than zero.")
                return False

        except ValueError:
            print("Salary must be a valid number.")
            return False

    elif updating_column == "experience":
        try:
            updating_value = int(updating_value)

            if updating_value < 0:
                print("Experience cannot be negative.")
                return False

        except ValueError:
            print("Experience must be a valid integer.")
            return False


    connection, cursor = connect_db()

    try:
        cursor.execute(
            f"UPDATE employees SET {updating_column} = ? WHERE employee_id = ?",
            (updating_value, employee_id)
        )

        if cursor.rowcount > 0:
            connection.commit()
            print("Employee data updated successfully.")
            return True

        else:
            print("No employee record was updated.")
            return False

    except sqlite3.Error as error:
        connection.rollback()
        print("Database error:", error)
        return False

    finally:
        connection.close()

def delete_employee(employee_id):

    # Check if employee exist
    employee = get_employee_by_id(employee_id)
    if employee is None:
        print("Employee doesn't exist.")
        return False

    connection, cursor = connect_db()

    try:
        cursor.execute("DELETE FROM employees WHERE employee_id = ?", (employee_id,))

        if cursor.rowcount > 0:
            connection.commit()
            print("Employee data deleted successfully.")
            return True

        else:
            print("No employee record was deleted.")
            return False

    except sqlite3.Error as error:
        connection.rollback()
        print("Database error:", error)
        return False

    finally:
        connection.close()

def get_department_employees(department):

    department = department.strip()
    connection, cursor = connect_db()
    try:
        cursor.execute("SELECT * FROM employees WHERE department = ?", (department,))
        employees = cursor.fetchall()
        return employees
    except sqlite3.Error as error:
        print("Database error:",error)
        return []

    finally:
        connection.close()

def get_employee_statistics():

    connection, cursor = connect_db()

    try:
        # Execute overall statistics query
        cursor.execute("SELECT COUNT(*), SUM(salary), AVG(salary), MAX(salary), MIN(salary) FROM employees")

        # Fetch overall statistics
        overall_data = cursor.fetchone()

        # Execute department-wise count query
        cursor.execute("SELECT department, COUNT(*) AS employee_count FROM employees GROUP BY department")

        # Fetch department-wise count
        department_wise_count = cursor.fetchall()

        # Execute department-wise average salary query
        cursor.execute("SELECT department, AVG(salary) AS average_salary FROM employees GROUP BY department")
        
        # Fetch department-wise average salary
        department_wise_average_salary = cursor.fetchall()

        # Return all statistics
        return (overall_data, department_wise_count, department_wise_average_salary)

    except sqlite3.Error as error:
        print("Database error:", error)
        return None

    finally:
        connection.close()
