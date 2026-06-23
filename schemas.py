from datetime import datetime

from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str

class EmployeeResponse(EmployeeCreate):
    id: int

    class Config:
        from_attributes = True

class ProjectCreate(BaseModel):
    project_name: str
    description:str


class ProjectResponse(ProjectCreate):
    id:int
    class Config:
        from_attributes = True

class TaskCreate(BaseModel):
    task_name: str
    status: str
    employee_id:int
    project_id:int

class TaskResponse(TaskCreate):
    id:int
    class Config:
        from_attributes=True

class TaskUpdateCreate(BaseModel):
    task_id:int
    remarks:str
    

class TaskUpdateResponse(TaskUpdateCreate):
    id:int
    updated_at:datetime
    
    class Config:
        from_attributes= True