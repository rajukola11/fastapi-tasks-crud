from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TaskCreate(BaseModel):
    title:str
    completed : bool

class TaskUpdate(BaseModel):
    title : Optional[str] = None
    completed : Optional[bool] = None

class TaskResponse(BaseModel):
    id:int
    title:str
    completed:bool
    created_at:datetime