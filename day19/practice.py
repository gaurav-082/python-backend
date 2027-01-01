from sqlalchemy import (
    create_engine,
    select, 
    String, 
    Float, 
    Integer
)

from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column
)

class Base(DeclarativeBase):
    pass


class Employee(Base):

    __tablename__ = "employees"

    employee_id: Mapped[int] = mapped_column(
        Integer,
        primary_key= True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable= False
    )

    department: Mapped[str] = mapped_column(
        String(50),
        nullable= False
    )
    salary: Mapped[float] = mapped_column(
        Float,
        nullable= False
    )

engine = create_engine("sqlite:///practice.db")
Base.metadata.create_all(engine)

from sqlalchemy.orm import sessionmaker

SessionLocal = sessionmaker(bind = engine)



# session = SessionLocal()

# employee = Employee(
#     employee_id=101,
#     name="Gaurav",
#     department="IT",
#     salary=30000
# )

# session.add(employee)

# session.commit()

# employees = session.query(Employee).all()

# for employee in employees:
#     print(
#         employee.employee_id,
#         employee.name,
#         employee.department,
#         employee.salary
#     )


# employee = session.get(Employee, 102)

# if employee:
#     print(employee.name)
# else:
#     print("Employee not found")


# employee = session.get(Employee, 101)

# if employee:
#     employee.salary = 35000
#     session.commit()
#     print("Employee salary updated successfully.")
# else:
#     print("Employee not found")


# employee = session.get(Employee, 101)

# if employee:
#     print(f"{employee.name}: ₹{employee.salary:.2f}")
# else:
#     print("Employee not found")


# employee = session.get(Employee, 101)

# if employee:
#     session.delete(employee)
#     session.commit()
#     print("Employee deleted successfully")
# else:
#     print("Employee not found")


# employee = session.get(Employee, 101)

# if employee:
#     print(employee.name)
# else:
#     print("Employee not found")

# try:

#     employee = Employee(
#         employee_id=101,
#         name="Gaurav",
#         department="IT",
#         salary=30000
#     )

#     session.add(employee)

#     session.commit()

# except Exception as error:

#     session.rollback()

#     print("Database error:", error)

# finally:
#     session.close()


# Create Session factory

# SessionLocal = sessionmaker(bind=engine)


# Perform database operations

# session = SessionLocal()

# try:

#     # Insert employee

#     employee = Employee(
#         employee_id=101,
#         name="Gaurav",
#         department="IT",
#         salary=30000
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


# finally:

#     session.close()

