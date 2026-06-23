from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/task_updates",
    tags=["Task Updates"]
)

@router.get("/")
def get_all_task_update(db:Session=Depends(get_db)):
    return crud.get_task_update(db)

@router.get("/{id}")
def get_task_update(id:int,db:Session=Depends(get_db)):
    task_update=crud.get_task_update_id(db,id)
    if not task_update:
        raise HTTPException(
            status_code=404,
            detail= "Task_update Not Found"
        )    
    return task_update

@router.post("/")
def create_task_update(task_update:schemas.TaskUpdateCreate, db:Session=Depends(get_db)):
    task_update=crud.create_task_update(db, task_update)

    return{
        "message":"Task_update Added Sucessfully",
        "Task_update": task_update
    }

@router.put("/{id}")
def update_task_updated(id:int,task_update:schemas.TaskUpdateCreate,
                    db:Session=Depends(get_db)):
    updated=crud.update_task_updated(db, id, task_update)

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Task_update Not Found"
        )
    return{
        "message":"Task_update Updated Sucessfully"
    }

@router.delete("/{id}")
def delete_task_update(id:int, db:Session=Depends(get_db)):
    del_task_update=crud.delete_task_update(db, id)

    if not del_task_update:
        raise HTTPException(
            status_code=404,
            detail="Task_update Not Found"
    )
    return{
        "message":"Task_update Deleted Sucessfully"
    }