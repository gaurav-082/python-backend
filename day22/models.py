from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, Float, String

from .database import Base 

class Employee(Base):

    __tablename__ = "employees"

    employee_id: Mapped[int] = mapped_column(
        Integer,
        primary_key= True,
        nullable= False
    )

    name: Mapped[str] = mapped_column(
        String,
        nullable= False
    )

    department: Mapped[str] = mapped_column(
        String,
        nullable= False
    )

    salary: Mapped[float] = mapped_column(
        Float,
        nullable= False
    )