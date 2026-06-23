

from sqlalchemy.orm import Session
from  models import Employees, Projects, Tasks, Task_updates
import schemas
import models

def create_employee(db:Session, employees:schemas.EmployeeCreate):
    db_employees=Employees(
        name=employees.name,
        email=employees.email,
        department=employees.department
    )
    db.add(db_employees)
    db.commit()
    db.refresh(db_employees)
    return db_employees

def get_employees(db:Session):
    return db.query(Employees).all()

def get_employee_id(db:Session,id:int):
    return db.query(models.Employees).filter(
        models.Employees.id==id).first()

def update_employee(db:Session, id:int, 
                    employees:schemas.EmployeeCreate):
    exist=get_employee_id(db,id)
    if not exist:
        return None
    for key, value in employees.dict().items():
        setattr(exist, key, value)    
    
    db.commit()
    db.refresh(exist)

    return exist

def delete_employee(db:Session, id:int):
    del_item=get_employee_id(db,id)
    if not del_item:
        return None
    db.delete(del_item)
    db.commit()

    return del_item


def create_project(db: Session, projects: schemas.ProjectCreate):
    db_project = Projects(
        project_name=projects.project_name,
        description=projects.description
    )

    db.add(db_project)
    db.commit()
    db.refresh(db_project)

    return db_project

def get_projects(db:Session):
    return db.query(Projects).all()

def get_project_id(db:Session,id:int):
    return db.query(models.Projects).filter(
        models.Projects.id==id).first()

def update_project(db:Session, id:int, 
                    projects:schemas.ProjectCreate):
    exist=get_project_id(db,id)
    if not exist:
        return None
    for key, value in projects.dict().items():
        setattr(exist, key, value)    
    
    db.commit()
    db.refresh(exist)

    return exist

def delete_project(db:Session, id:int):
    del_item=get_project_id(db,id)
    if not del_item:
        return None
    db.delete(del_item)
    db.commit()

    return del_item

def create_task(db: Session, tasks: schemas.TaskCreate):

    db_task = Tasks(
    task_name=tasks.task_name,
    status=tasks.status,
    employee_id=tasks.employee_id,
    project_id=tasks.project_id
)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task

def get_task(db:Session):
    return db.query(Tasks).all()

def get_task_id(db:Session,id:int):
    return db.query(models.Tasks).filter(
        models.Tasks.id==id).first()

def update_task(db: Session, id: int,
                tasks: schemas.TaskCreate):
    exist=get_task_id(db,id)
    if not exist:
        return None
    for key, value in tasks.dict().items(): 
        setattr(exist, key, value)    
    
    db.commit()
    db.refresh(exist)

    return exist

def delete_task(db:Session, id:int):
    del_item=get_task_id(db,id)
    if not del_item:
        return None
    db.delete(del_item)
    db.commit()

    return del_item


def create_task_update(db: Session, task_updates: schemas.TaskUpdateCreate):

    task_update = Task_updates(
    task_id=task_updates.task_id,
    remarks=task_updates.remarks
    
)
    db.add(task_update)
    db.commit()
    db.refresh(task_update)

    return task_update

def get_task_update(db:Session):
    return db.query(Task_updates).all()

def get_task_update_id(db:Session,id:int):
    return db.query(models.Task_updates).filter(
        models.Task_updates.id==id).first()

def update_task_updated(db: Session, id: int,
                task_update: schemas.TaskUpdateCreate):
    exist=get_task_update_id(db,id)
    if not exist:
        return None
    for key, value in task_update.dict().items(): 
        setattr(exist, key, value)    
    
    db.commit()
    db.refresh(exist)

    return exist

def delete_task_update(db:Session, id:int):
    del_item=get_task_update_id(db,id)
    if not del_item:
        return None
    db.delete(del_item)
    db.commit()

    return del_item

