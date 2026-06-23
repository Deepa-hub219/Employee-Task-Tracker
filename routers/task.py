from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.get("/")
def get_all_task(db:Session=Depends(get_db)):
    return crud.get_task(db)

@router.get("/{id}")
def get_task(id:int,db:Session=Depends(get_db)):
    task=crud.get_task_id(db,id)
    if not task:
        raise HTTPException(
            status_code=404,
            detail= "Task Not Found"
        )    
    return task

@router.post("/")
def create_task(tasks:schemas.TaskCreate, db:Session=Depends(get_db)):
    emp_task=crud.create_task(db, tasks)

    return{
        "message":"Task Added Successfully",
        "Task": emp_task
    }

@router.put("/{id}")
def update_task(id:int,tasks:schemas.TaskCreate,
                    db:Session=Depends(get_db)):
    updated=crud.update_task(db, id, tasks)

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Task Not Found"
        )
    return{
        "message":"Task Updated Successfully"
    }

@router.delete("/{id}")
def delete_task(id:int, db:Session=Depends(get_db)):
    del_task=crud.delete_task(db, id)

    if not del_task:
        raise HTTPException(
            status_code=404,
            detail="Task Not Found"
    )
    return{
        "message":"Task Deleted Successfully"
    }