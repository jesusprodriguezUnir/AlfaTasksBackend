from pydantic import BaseModel
from typing import Optional, Literal

class TaskBase(BaseModel):
    title: str
    completed: bool = False
    priority: Literal['high', 'medium', 'low']

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    pass

class TaskOut(TaskBase):
    id: int
    class Config:
        orm_mode = True

class ProjectBase(BaseModel):
    name: str
    progress: float
    deadline: str
    status: Literal['active', 'pending', 'completed']

class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(ProjectBase):
    pass

class ProjectOut(ProjectBase):
    id: int
    class Config:
        orm_mode = True
