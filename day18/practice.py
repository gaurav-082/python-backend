import sqlite3

connection = sqlite3.connect("day18/practice.db")

cursor = connection.cursor()

connection.commit()


cursor.execute("""
CREATE TABLE IF NOT EXISTS departments(
    department_id INTEGER PRIMARY KEY,
    department_name TEXT UNIQUE NOT NULL
    )
""")

department_values = [(1,'IT'),
(2,'HR'),
(3,'Finance')]

cursor.executemany("INSERT OR IGNORE INTO departments VALUES (?, ?)",department_values)

connection.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    employee_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    salary REAL CHECK (salary > 0),
    experience INTEGER CHECK (experience >=0),
    department_id INTEGER,
    FOREIGN KEY (department_id) REFERENCES departments (department_id)
)
""")

connection.commit()

employee_value = [(101, 'Gaurav', 30000, 2, 1),
(102, 'Rahul',35000, 3, 2),
(103, 'Amit', 45000, 5, 1),
(104, 'Priya', 52000, 7, 3),
(105, 'Neha', 40000, 4, 2)
]

cursor.executemany("""
INSERT OR IGNORE INTO employees
(employee_id, name, salary, experience, department_id)
VALUES (?, ?, ?, ? ,?)
""",employee_value)

connection.commit()


cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_employee_department
ON employees(department_id)
""")

connection.commit()

cursor.execute("PRAGMA index_list('employees')")

index_data = cursor.fetchall()

for index in index_data:
    print(index)

cursor.execute("PRAGMA index_info('idx_employee_department')")

data = cursor.fetchone()
print(data)

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT *
FROM employees
WHERE department_id = ?
""", (1,))

data = cursor.fetchall()

for data1 in data:
    print(data1)

cursor.execute("DROP INDEX idx_employee_department")

connection.commit()

cursor.execute("PRAGMA index_info('idx_employee_department')")

data = cursor.fetchone()
print(data)

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_id INTEGER PRIMARY KEY,
    account_holder TEXT NOT NULL,
    balance REAL CHECK(balance >= 0)
)
""")

account_values = [(101,'Gaurav',10000),(102, 'Rahul',5000)]

cursor.executemany("""
INSERT OR IGNORE INTO accounts
(account_id, account_holder, balance)
VALUES (?, ?, ?)"""
,account_values)

connection.commit()

try:
    cursor.execute("BEGIN TRANSACTION")

    cursor.execute("""
    UPDATE accounts
    SET balance = balance - ?
    WHERE account_id = ?""",(5000,101))

    if cursor.rowcount == 0:
        raise ValueError("Account ID does not exist!")

    cursor.execute("""UPDATE accounts
    SET balance = balance + ?
    WHERE account_id = ?""",(5000,103))

    if cursor.rowcount == 0:
        raise ValueError("Account ID does not exist!")

    connection.commit()

except sqlite3.Error as error:
    connection.rollback()
    print("Transaction failed:", error)

except ValueError as e:
    connection.rollback()
    print("Transaction failed:", e)

cursor.execute("SELECT * FROM accounts")

account_data = cursor.fetchall()

for accounts in account_data:
    print(accounts)

cursor.execute("""
    EXPLAIN QUERY PLAN
    SELECT *
    FROM employees
    WHERE salary > ?
""", (30000,))

salary_data = cursor.fetchall()

for data in salary_data:
    print(data)

cursor.execute("""
CREATE INDEX idx_employee_salary
ON employees (salary)
""")

connection.commit()

cursor.execute("""
    EXPLAIN QUERY PLAN
    SELECT *
    FROM employees
    WHERE salary > ?
""", (30000,))

salary_data = cursor.fetchall()

for data in salary_data:
    print(data)

