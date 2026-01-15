from fastapi import FastAPI,Depends,status,HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import TaskModel
from schemas import TaskCreate,TaskUpdate,TaskResponse
from typing import List

app = FastAPI()

@app.get("/tasks",response_model=List[TaskResponse])
def get_all_tasks(db:Session=Depends(get_db)):
    all_tasks = db.query(TaskModel).all()
    return all_tasks

@app.post("/tasks",status_code=status.HTTP_201_CREATED)
def create_a_task(task_data:TaskCreate, db:Session=Depends(get_db)):
    new_task = TaskModel(**task_data.model_dump())
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.get("/tasks/{task_id}",response_model=TaskResponse)
def get_a_task(task_id:int,db:Session=Depends(get_db))->TaskResponse:
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not Found"
        )
    return task

@app.put("/tasks/{task_id}",response_model=TaskResponse)
def update_a_task(task_id:int,update_task_data:TaskUpdate,db:Session = Depends(get_db))->TaskResponse:
    update_task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not update_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not Found"
        )
    for key,value in update_task_data.model_dump(exclude_unset=True).items():
        setattr(update_task,key,value)
    db.commit()
    db.refresh(update_task)
    return update_task

@app.delete("/tasks/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_a_task(task_id:int,db:Session=Depends(get_db)):
    delete_task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not delete_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    db.delete(delete_task)
    db.commit()
    return 