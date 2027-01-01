import sqlite3

connection = sqlite3.connect("day16/company1.db")

print("Database connected successfully")

cursor = connection.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS employees
(
    employee_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL,
    experience INTEGER NOT NULL
)
""")

connection.commit()

user_data = [(101, 'Gaurav', 'IT', 26500, 1),
(102, 'Rahul', 'HR', 30000, 2),
(103, 'Amit', 'IT', 45000, 5),
(104, 'Priya', 'Finance', 52000, 7),
(105, 'Neha', 'HR', 40000, 4),
(106, 'Karan', 'IT', 65000, 10)]

try:
    cursor.executemany(
        "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
        user_data
    )
    connection.commit()

except sqlite3.IntegrityError:
    connection.rollback()
    print("Some employee IDs already exist.")


cursor.execute("SELECT * FROM employees")

employees = cursor.fetchall()

print("Employee Records: ")

for employee in employees:
    print(employee)

# Exercise 9 

employee_data = (107, 'Manish', 'Compliance', 42000, 2)
cursor.execute("INSERT INTO employees VALUES (?, ?, ?, ?, ?)",employee_data)
connection.commit()

cursor.execute("SELECT * FROM employees")
employees = cursor.fetchall()
print("Employee Records: ")
for employee in employees:
    print(employee)

cursor.execute("SELECT * FROM employees WHERE employee_id = ?",(103,))
employee_data = cursor.fetchone()
print(employee_data)

cursor.execute("UPDATE employees SET salary = ? WHERE employee_id = ?", (32000, 101))
connection.commit()

cursor.execute("DELETE FROM employees WHERE employee_id = ?", (103,))
connection.commit()

cursor.execute("SELECT * FROM employees")
employees = cursor.fetchall()
print("Final Employee Records: ")
for employee in employees:
    print(employee)

connection.close()

