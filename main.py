from fastapi import FastAPI
from database import Base, engine


from routers import employee, project, task, task_update

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Movie Management API")

app.include_router(employee.router)
app.include_router(project.router)
app.include_router(task.router)
app.include_router(task_update.router)


@app.get("/")
def home():
    return {
        "message": "Employee Task Tracker  API Running Successfully"
    }