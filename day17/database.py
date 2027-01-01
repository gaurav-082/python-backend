import sqlite3

def connect_db():

    connection = sqlite3.connect("day17/company.db")
    cursor = connection.cursor()

    return connection, cursor

def get_all_employee_reports():

    connection, cursor = connect_db()
    try:

        cursor.execute("""
            
            SELECT e.name, e.employee_id, e.salary, e.experience, e.department_id, d.department_name
            FROM employees e
            INNER JOIN departments d
            ON e.department_id = d.department_id
            """)
        data = cursor.fetchall()
        return data
    finally:
        connection.close()

def get_department_employees(department):

    connection, cursor = connect_db()
    department = department.strip()
    try:

        cursor.execute("""
            
            SELECT e.name, e.employee_id, e.salary, e.experience, e.department_id, d.department_name
            FROM employees e
            INNER JOIN departments d
            ON e.department_id = d.department_id
            WHERE d.department_name = ?
            """, (department,))
        
        data = cursor.fetchall()
        return data

    finally:
        connection.close()

def get_department_employee_count():

    connection, cursor = connect_db()

    try:

        cursor.execute("""
            
            SELECT d.department_name, COUNT(e.employee_id) AS total_employees
            FROM departments d
            LEFT JOIN employees e
            ON d.department_id = e.department_id
            GROUP BY d.department_name, d.department_id
            """)
        
        data = cursor.fetchall()
        return data
    finally:
        connection.close()

def get_department_average_salary():

    connection, cursor = connect_db()
    try:

        cursor.execute("""
            
            SELECT d.department_name, AVG(e.salary) AS avg_salary
            FROM departments d
            LEFT JOIN employees e
            ON d.department_id = e.department_id
            GROUP BY d.department_name, d.department_id
            """)
        
        data = cursor.fetchall()
        return data
    finally:
        connection.close()

def get_above_average_salary_employees():

    connection, cursor = connect_db()
    try:
        cursor.execute("""
            SELECT name
            FROM employees
            WHERE salary > (
                SELECT AVG(salary)
                FROM employees)
            """)
        data = cursor.fetchall()
        return data
    finally:
        connection.close()
    

def get_empty_departments():

    connection, cursor = connect_db()
    try:

        cursor.execute("""
            SELECT d.department_name
            FROM departments d
            WHERE NOT EXISTS (
                SELECT 1
                FROM employees e
                WHERE d.department_id = e.department_id)
            """)
        data = cursor.fetchall()
        return data
    finally:
        connection.close()   

def get_employee_salary_categories():

    connection, cursor = connect_db()
    try:

        cursor.execute("""
            SELECT name, salary,
                CASE
                    WHEN salary >= 50000 THEN 'High Salary'
                    WHEN salary >= 35000 THEN 'Medium Salary'
                    ELSE 'Low Salary'
                END AS salary_status
            FROM employees
        """)
        data = cursor.fetchall()

        return data
    finally:
        connection.close()
