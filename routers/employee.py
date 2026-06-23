from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)

@router.get("/")
def get_all_employees(db:Session=Depends(get_db)):
    return crud.get_employees(db)

@router.get("/{id}")
def get_employee(id:int,db:Session=Depends(get_db)):
    employee=crud.get_employee_id(db,id)
    if not employee:
        raise HTTPException(
            status_code=404,
            detail= "Employee Not Found"
        )    
    return employee

@router.post("/")
def create_employee(employees:schemas.EmployeeCreate, db:Session=Depends(get_db)):
    employee=crud.create_employee(db, employees)

    return{
        "message":"Employee Added Successfully",
        "Employee": employee
    }

@router.put("/{id}")
def update_employee(id:int,employees:schemas.EmployeeCreate,
                    db:Session=Depends(get_db)):
    updated=crud.update_employee(db, id, employees)

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )
    return{
        "message":"Employee Updated Successfully"
    }

@router.delete("/{id}")
def delete_employee(id:int, db:Session=Depends(get_db)):
    del_employee=crud.delete_employee(db, id)

    if not del_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
    )
    return{
        "message":"Employee Deleted Successfully"
    }