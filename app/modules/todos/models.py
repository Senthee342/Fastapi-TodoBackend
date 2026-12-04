from pydantic import BaseModel 
from datetime import date
class Todo(BaseModel):
    id: int
    title: str
    description: str 
    date: date