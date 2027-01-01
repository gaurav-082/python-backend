import sqlite3

connection = sqlite3.connect("day16/company.db")

print("Database connected successfully!")

cursor = connection.cursor()

# Create Table

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    employee_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL,
    experience INTEGER
)
"""
)

connection.commit()

# Insert employee details

cursor.executemany("""
INSERT INTO employees
(employee_id, name, department, salary, experience)
VALUES(?, ?, ?, ?, ?)
""", [(102,'Rohit','IT',32700,2),(103,'Pankaj','HR',50000,4)])

connection.commit()

# Retrieve records

cursor.execute("SELECT * FROM employees")
employees = cursor.fetchall()
for employee in employees:
    print(employee)


# Search employee

employee_id = 102
cursor.execute("SELECT * FROM employees WHERE employee_id = ?",(employee_id,))
employee = cursor.fetchone()
print(employee)

salary = 32700
cursor.execute("SELECT * FROM employees WHERE salary <= ?",(salary,))
employees = cursor.fetchall()
for employee in employees:
    print(employee)

salary = 35000
employee_id = 101
cursor.execute("UPDATE employees SET salary = ? WHERE employee_id = ?",(salary,employee_id))
connection.commit()

employee_id = 101
cursor.execute("SELECT * FROM employees WHERE employee_id = ?",(employee_id,))
employee = cursor.fetchone()
print(employee)

employee_id = 103
cursor.execute("DELETE FROM employees WHERE employee_id = ?",(employee_id,))
connection.commit()

connection.close()


