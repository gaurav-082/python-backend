from day19.database import Base

from sqlalchemy import String, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column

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

    experience: Mapped[int] = mapped_column(
        Integer,
        nullable= False
    )

