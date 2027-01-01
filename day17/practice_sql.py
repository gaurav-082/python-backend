# Exercise 8 

import sqlite3

connection = sqlite3.connect("day17/company.db")

cursor = connection.cursor()

cursor.execute("""
SELECT e.name, d.department_name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id
""")

data = cursor.fetchall()


for employee_data in data:
    print(employee_data)


user_department = input("Enter the department name: ").strip()

cursor.execute("""
    SELECT e.name, d.department_name
    FROM employees e
    INNER JOIN departments d
    ON e.department_id = d.department_id
    WHERE d.department_name = ?
""", (user_department,))

data = cursor.fetchall()


for employee_data in data:
    print(employee_data)

connection.close()
