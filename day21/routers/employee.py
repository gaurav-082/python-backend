from fastapi import APIRouter
from fastapi import HTTPException
from ..schemas import Employee, EmployeeResponse, EmployeeUpdate

from ..data import records

router = APIRouter(prefix="/employees", tags=["Employee"])

@router.get("/")
def employees(department: str|None = None):

    if department == None:
        return records
    else:
        result = []
        for employee in records:
            if employee["department"] == department:
                result.append(employee)
        return result
    


@router.get("/{employee_id}",response_model=EmployeeResponse)
def get_employee(employee_id: int):

    
    for employee in records:
        if employee["employee_id"] == employee_id:
            return employee
        
    raise HTTPException(status_code=404, detail="Employee not found")

@router.post("/",status_code= 201)
def create_employee(employee:Employee):

    for data in records:
        if data["employee_id"] == employee.employee_id:
            raise HTTPException(status_code=409, detail="Employee ID already exists.")

        
    employee = employee.model_dump()

    records.append(employee)
    return {
    "message": "Employee created successfully",
    "employee": employee
    }
            

@router.put("/{employee_id}")
def update_employee(employee_id: int,employee:Employee):

    for index in range(len(records)):
        if records[index]["employee_id"] == employee_id:

            if employee.employee_id == employee_id:

                employee = employee.model_dump()

                
                records[index] = employee
                return {
                    "message": "Employee updated successfully",
                    "employee": employee
                }
            else:
                raise HTTPException(status_code= 400, detail="Employee ID in URL and request body do not match")
            
    raise HTTPException(status_code=404, detail="Employee does not exist.")

        
@router.patch("/{employee_id}")
def patch_employee(employee_id: int, new_detail: EmployeeUpdate):

    for index in range(len(records)):

        if records[index]["employee_id"] == employee_id:
            new_detail = new_detail.model_dump(exclude_unset = True)
            records[index].update(new_detail)

            return{
                    "message": "Employee updated successfully",
                    "employee": records[index]
                }
    raise HTTPException(status_code= 404, detail="Employee not found")

@router.delete("/{employee_id}", status_code= 204)
def delete_employee(employee_id:int):

    for index in range(len(records)):

        if records[index]["employee_id"] == employee_id:
            deleted_data = records[index]
            del records[index]

            return {
                    "message": "Employee deleted successfully",
                    "employee": deleted_data
                }

    raise HTTPException(status_code= 404, detail="Employee not found")
