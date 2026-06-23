
from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from database import Base


class Employees(Base):
    __tablename__="employees"

    id = Column(Integer,primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String(50), unique=True)
    department = Column(String(50))

class Projects(Base):
    __tablename__="projects"

    id = Column(Integer,primary_key=True, index=True)
    project_name = Column(String(100))
    description = Column(String(255))


class Tasks(Base):
    __tablename__="tasks"

    id = Column(Integer,primary_key=True, index=True)
    task_name = Column(String(100))
    status = Column(String(50), default="Pending")
    employee_id = Column(Integer, ForeignKey("employees.id"))
    project_id = Column(Integer, ForeignKey("projects.id"))

class Task_updates(Base):
    __tablename__="task_updates"

    id = Column(Integer,primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("tasks.id"))
    remarks = Column(String(50))
    updated_at = Column(DateTime, default=datetime.utcnow)
   