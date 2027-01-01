from pydantic import BaseModel, Field

class Employee(BaseModel):

    employee_id :int 
    name: str = Field(min_length = 3)
    department: str = Field(min_length = 2)
    salary: float = Field(gt = 0)

class EmployeeUpdate(BaseModel):

    name: str|None =Field(default = None, min_length = 3)
    department: str|None =Field(default = None, min_length = 2)
    salary: float|None =Field(default = None, gt = 0)

class EmployeeResponse(BaseModel):

    employee_id : int
    name: str = Field(min_length = 3)
    department: str = Field(min_length = 2)
    salary: float = Field(gt = 0)
