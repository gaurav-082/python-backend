import sqlite3

connection = sqlite3.connect("day17/company.db")

# Enable foreign keys support
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

# # Create department table
# cursor.execute("""CREATE TABLE IF NOT EXISTS departments(
#     department_id INTEGER PRIMARY KEY,
#     department_name TEXT NOT NULL UNIQUE
# )
# """)

# # Employees table
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS employees (
#     employee_id INTEGER PRIMARY KEY,
#     name TEXT NOT NULL,
#     salary INTEGER NOT NULL,
#     experience INTEGER NOT NULL,
#     department_id INTEGER,
#     FOREIGN KEY(department_id)
#     REFERENCES departments(department_id)
# )
# """)
# # Sample data

# departments = [(1,'IT'), (2, 'HR'), (3, "Finance"), (4, 'Marketing'), (5, "Operations")]

# cursor.executemany(
#     "INSERT OR IGNORE INTO departments VALUES (?, ?)",
#     departments
# )

# # Samples Employees
# employees = [
#     (101, "Gaurav", 30000, 1, 1),
#     (102, "Rahul", 35000, 2, 2),
#     (103, "Amit", 45000, 5, 1),
#     (104, "Priya", 52000, 7, 3),
#     (105, "Neha", 40000, 4, 2),
#     (106, "Karan", 65000, 10, 1),
#     (107, "Manish", 42000, 3, 4),
#     (108, "Sneha", 55000, 6, 3)
# ]

# cursor.executemany(
#     "INSERT OR IGNORE INTO employees VALUES (?, ?, ?, ?, ?)",
#     employees)

# connection.commit()

# print("Database and sample records created successfully.")

# # connection.close()

# cursor.execute("""SELECT 
# employees.employee_id, employees.name, departments.department_name 
# FROM employees 
# INNER JOIN departments
# ON departments.department_id = employees.department_id
# """)

# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)


# cursor.execute("INSERT OR IGNORE INTO employees VALUES (?, ?, ?, ?, ?)",
#                (109, 'Rohit', 38000, 2, None)
# )

# connection.commit()

# cursor.execute("""SELECT 
# employees.employee_id, employees.name, departments.department_name 
# FROM employees 
# LEFT JOIN departments
# ON employees.department_id = departments.department_id
# """)

# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

# cursor.execute("""SELECT 
# e.employee_id, e.name, d.department_name 
# FROM employees AS e
# INNER JOIN departments as d
# ON e.department_id = d.department_id
# WHERE d.department_name = 'IT'
# """)

# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

# cursor.execute("""SELECT 
# e.employee_id, e.name, e.salary, d.department_name 
# FROM employees AS e
# INNER JOIN departments as d
# ON e.department_id = d.department_id
# WHERE d.department_name = 'IT' AND e.salary > 40000
# """)

# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

# cursor.execute("""
# SELECT d.department_name, COUNT(e.employee_id) AS total_employees
# FROM departments as d
# LEFT JOIN employees AS e
# ON d.department_id = e.department_id
# GROUP BY d.department_name, d.department_id
# HAVING total_employees > 1
# """)

# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

# cursor.execute("""
# SELECT name, salary
# FROM employees
# WHERE salary > (
#     SELECT AVG(salary)
#     FROM employees
# )
# """)

# data = cursor.fetchall()
# for employee_data in data:
#     print(employee_data)


# cursor.execute("""
# SELECT name, department_id
# FROM employees
# WHERE department_id IN (
#     SELECT department_id
#     FROM employees
#     GROUP BY department_id
#     HAVING COUNT(*) > 1
# )
# """)

# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

# cursor.execute("""
# SELECT department_name
# FROM departments AS d
# WHERE EXISTS(
#     SELECT 1
#     FROM employees AS e
#     WHERE e.department_id = d.department_id
# )
# """)

# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

# cursor.execute("""
# SELECT department_name
# FROM departments AS d
# WHERE NOT EXISTS(
#     SELECT 1
#     FROM employees AS e
#     WHERE e.department_id = d.department_id
# )
# """)

# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

cursor.execute("""
SELECT name, salary,
    CASE
        WHEN salary >= 50000 THEN 'High Salary'
        WHEN salary >= 35000 THEN 'Medium Salary'
        ELSE 'Low Salary'
    END AS salary_status
FROM employees
ORDER BY salary ASC
""")
data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

# cursor.execute("""
# SELECT 
#     CASE
#         WHEN salary >= 50000 THEN 'High'
#         ELSE 'Below 50000'
#     END AS salary_category,
#     COUNT(*) AS total_employees
# FROM employees
# GROUP BY salary_category
# """)
# data = cursor.fetchall()

# for employee_data in data:
#     print(employee_data)

connection.close()