from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)

@router.get("/")
def get_all_projects(db:Session=Depends(get_db)):
    return crud.get_projects(db)

@router.get("/{id}")
def get_project(id:int,db:Session=Depends(get_db)):
    project=crud.get_project_id(db,id)
    if not project:
        raise HTTPException(
            status_code=404,
            detail= "Project Not Found"
        )    
    return project

@router.post("/")
def create_project(projects:schemas.ProjectCreate, db:Session=Depends(get_db)):
    project=crud.create_project(db, projects)

    return{
        "message":"Project Added Successfully",
        "Project": project
    }

@router.put("/{id}")
def update_project(id:int,projects:schemas.ProjectCreate,
                    db:Session=Depends(get_db)):
    updated=crud.update_project(db, id, projects)

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Project Not Found"
        )
    return{
        "message":"Project Updated Successfully"
    }

@router.delete("/{id}")
def delete_project(id:int, db:Session=Depends(get_db)):
    del_project=crud.delete_project(db, id)

    if not del_project:
        raise HTTPException(
            status_code=404,
            detail="project Not Found"
    )
    return{
        "message":"Project Deleted Successfully"
    }