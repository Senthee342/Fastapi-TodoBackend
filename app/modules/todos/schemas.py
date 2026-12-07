from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

from app.modules.todos.enums import TodoPriority, TodoStatus

class TodoBase(BaseModel):
    title: str = Field(min_length=1, max_length=255, example=["Team meeting"])
    description: str | None = Field(default=None, example=["Discuss project updates"])
    priority: TodoPriority = Field(default=TodoPriority.Medium, example=[TodoPriority.Medium])
    due_date: datetime | None = Field(default=None)


class TodoCreate(TodoBase):
    pass 

class TodoUpdate(TodoBase):
    status: TodoStatus = TodoStatus.PENDING

class TodoResponse(TodoBase):
    id: str
    status: TodoStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class PaginatedTodosResponse(BaseModel):
    items: list[TodoResponse]
    total: int
    page: int
    limit: int
    pages: int