from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Employee
from ..schemas import EmployeeCreate, EmployeeUpdate
from sqlalchemy.exc import IntegrityError

router = APIRouter(prefix="/employees", tags=["Employee"])

@router.get("/")
def employees(db: Session = Depends(get_db)):
    
    result = db.query(Employee).all()
    return result

@router.get("/{employee_id}")
def get_employee(employee_id:int, db: Session = Depends(get_db)):

    records = db.query(Employee).filter(Employee.employee_id == employee_id).first()

    if records is None:    
        raise HTTPException(status_code=404, detail="Employee not found")
    return records

@router.post("/",status_code= 201)
def create_employee(employee:EmployeeCreate, db: Session = Depends(get_db)):

    record = db.query(Employee).filter(Employee.employee_id == employee.employee_id).first()
    
    if record is not None:
        raise HTTPException(status_code=409, detail="Employee ID already exists.")

    try:
        employee_data = employee.model_dump()

        employee = Employee(**employee_data)

        db.add(employee)
        db.commit()
        db.refresh(employee)

        return {
            "message": "Employee created successfully",
            "employee": employee    
        }
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Database integrity error: Employee could not be created."
        )

@router.put("/{employee_id}")
def update_employee(employee_id: int, employee:EmployeeCreate,db: Session = Depends(get_db)):

    record = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if record is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    if record.employee_id == employee.employee_id:
        employee_data = employee.model_dump()
        for key, value in employee_data.items():
            setattr(record, key, value)
        db.commit()
        db.refresh(record)
        return {
                "message": "Employee updated successfully",
                "employee": record
                }
    else:
        raise HTTPException(status_code= 400, detail="Employee ID in URL and request body do not match")

@router.patch("/{employee_id}")
def patch_employee(employee_id: int, new_detail:EmployeeUpdate,db: Session = Depends(get_db)):

    record = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if record is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    
    new_detail = new_detail.model_dump(exclude_unset=True, exclude_none=True)

    if not new_detail:
        raise HTTPException(
        status_code=400,
        detail="At least one field is required for update"
        )
    for key, value in new_detail.items():
        setattr(record, key, value)
    db.commit()
    db.refresh(record)
    return {
            "message": "Employee updated successfully",
            "employee": record
            }

@router.delete("/{employee_id}", status_code= 200)
def delete_employee(employee_id:int, db: Session = Depends(get_db)):

    record = db.query(Employee).filter(Employee.employee_id == employee_id).first()
   
    if record is None:
        raise HTTPException(status_code= 404, detail="Employee not found")
    deleted_data = {
            "employee_id": record.employee_id,
            "name": record.name,
            "department": record.department,
            "salary": record.salary
        }
    db.delete(record)
    db.commit()

    return {
            "message": "Employee deleted successfully",
            "employee": deleted_data
            }

    



