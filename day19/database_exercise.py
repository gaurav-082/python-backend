
# from sqlalchemy import create_engine, text
# from sqlalchemy.orm import sessionmaker

# engine = create_engine("sqlite:///day19/company.db")

# SessionLocal = sessionmaker(bind=engine)

# print("Engine:", engine)

# # Verify database connection
# with engine.connect() as connection:
#     result = connection.execute(text("SELECT 1"))
#     print("Connection test:", result.scalar())


# from sqlalchemy import String, Float, Integer, select
# from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# class Base(DeclarativeBase):
#     pass

# class Employee(Base):

#     __tablename__ = "employees"

#     employee_id: Mapped[int] = mapped_column(
#         Integer,
#         primary_key= True
#     )
#     name: Mapped[str] = mapped_column(
#         String(100),
#         nullable= False
#     )

#     department: Mapped[str] = mapped_column(
#         String(50),
#         nullable= False
#     )

#     salary: Mapped[float] = mapped_column(
#         Float,
#         nullable= False
#     )

#     experience: Mapped[int] = mapped_column(
#         Integer,
#         nullable= False
#     )

# Base.metadata.create_all(engine)

# session = SessionLocal()

# try:
#     emp1 = Employee(
#         employee_id = 101,
#         name = "Gaurav",
#         department = "IT",
#         salary = 30000,
#         experience = 2
#     )

#     emp2 = Employee(
#         employee_id = 102,
#         name = "Rahul",
#         department = "HR",
#         salary = 35000,
#         experience = 3
#     )

#     emp3 = Employee(
#         employee_id = 103,
#         name = "Amit",
#         department = "IT",
#         salary = 45000,
#         experience = 5
#     )

#     emp4 = Employee(
#         employee_id = 104,
#         name = "Priya",
#         department = "Finace",
#         salary = 52000,
#         experience = 7
#     )

#     emp5 = Employee(
#         employee_id = 105,
#         name = "Neha",
#         department = "HR",
#         salary = 40000,
#         experience = 4
#     )

#     session.add_all([emp1,emp2,emp3,emp4, emp5])
#     session.commit()

# except Exception as error:
#     session.rollback()
#     print(f"Database error: {error}")

# finally:
#     session.close()



# session = SessionLocal()

# statement = select(Employee)
# result = session.scalars(statement).all()

# for employee in result:
#     print(employee.name)


# statement = select(Employee).where(Employee.employee_id == 101)

# employee = session.scalars(statement).first()

# if employee:
#     print(f"Employee ID: {employee.employee_id}")
#     print(f"Employee Name: {employee.name}")
#     print(f"Department: {employee.department}")
#     print(f"Salary: ₹{employee.salary:.2f}")
#     print(f"Experience: {employee.experience}")

# else:
#     print("Employee not found")


# statement = select(Employee).where(Employee.department == "IT")

# result = session.scalars(statement).all()

# if result:
#     for employee in result:
#         print(f"Employee ID: {employee.employee_id}")
#         print(f"Employee Name: {employee.name}")
#         print(f"Department: {employee.department}")
#         print(f"Salary: ₹{employee.salary:.2f}")
#         print(f"Experience: {employee.experience}")
#         print("-"*30)
# else:
#     print("There is no employee from IT department in the database")

# statement = select(Employee).where(Employee.salary > 40000)

# result = session.scalars(statement).all()

# if result:
#     for employee in result:
#         print(f"Employee ID: {employee.employee_id}")
#         print(f"Employee Name: {employee.name}")
#         print(f"Department: {employee.department}")
#         print(f"Salary: ₹{employee.salary:.2f}")
#         print(f"Experience: {employee.experience}")
#         print("-"*30)
# else:
#     print("There is no employee whose salary is greater than ₹40000 in the database")

# statement = select(Employee).order_by(Employee.salary.desc())

# result = session.scalars(statement).all()

# if result:
#     for employee in result:
#         print(f"Employee ID: {employee.employee_id}")
#         print(f"Employee Name: {employee.name}")
#         print(f"Department: {employee.department}")
#         print(f"Salary: ₹{employee.salary:.2f}")
#         print(f"Experience: {employee.experience}")
#         print("-"*30)
# else:
#     print("There is no employee in the database")


# statement = select(Employee).where(Employee.employee_id == 101)

# employee = session.scalars(statement).first()

# if employee:
#     employee.salary = 35000
#     session.commit()
# else:
#     print("Employee not found")


# statement = select(Employee).where(Employee.employee_id == 102)

# employee = session.scalars(statement).first()

# if employee:
#     employee.department = 'Finance'
#     session.commit()
# else:
#     print("Employee not found")

# statement = select(Employee).where(Employee.employee_id == 105)

# employee = session.scalars(statement).first()

# if employee:
#     session.delete(employee)
#     session.commit()
# else:
#     print("Employee not found")


# statement = select(Employee)

# result = session.scalars(statement).all()

# if result:
#     for employee in result:
#         print(f"Employee ID: {employee.employee_id}")
#         print(f"Employee Name: {employee.name}")
#         print(f"Department: {employee.department}")
#         print(f"Salary: ₹{employee.salary:.2f}")
#         print(f"Experience: {employee.experience}")
#         print("-"*30)
# else:
#     print("There is no employee in the database")

# session.close()

# session = SessionLocal()

# try:

#     # Insert employee

#     employee = Employee(
#         employee_id=101,
#         name="Gaurav",
#         department="IT",
#         salary=30000,
#         experience = 3
#     )

#     session.add(employee)

#     session.commit()


#     # Retrieve all employees

#     statement = select(Employee)

#     employees = session.scalars(statement).all()

#     for emp in employees:

#         print(
#             emp.employee_id,
#             emp.name,
#             emp.department,
#             emp.salary
#         )


# except Exception as error:

#     session.rollback()

#     print("Error:", error)


# session = SessionLocal()

# employee = session.get(Employee, 106)

# if employee is None:
#     print("Rollback successful. Employee 106 does not exist.")
# else:
#     print("Rollback failed. Employee 106 exists.")

# session.close()


# Employee Management System using SQLAlchemy ORM






    

