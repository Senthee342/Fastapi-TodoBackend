import math

from app.core.exceptions import TodoNotFound
from app.modules.todos.models import TodoModel
from app.modules.todos.enums import TodoStatus
from app.modules.todos.repository import TodoRepository
from app.modules.todos.schemas import TodoCreate, TodoUpdate

class TodoService:
    def __init__(self, repo: TodoRepository):
        self.repo = repo

    def create_todo(self, data: TodoCreate):
        todo = TodoModel(**data.model_dump())
        return self.repo.create(todo)

    def get_todo(self, todo_id: str) -> TodoModel:
        todo = self.repo.get_by_id(todo_id)
        if todo is None:
            raise TodoNotFound(todo_id)
        return todo

    def list_todos(self, status, priority, search, page: int, limit: int) -> dict:
        offset = (page - 1) * limit
        items, total = self.repo.list(status, priority, search, offset, limit)
        return {
            "items": items,
            "total": total,
            "page": page,
            "limit": limit,
            "pages": math.ceil(total / limit)
        }

    def update_todo(self, todo_id: str, data: TodoUpdate) -> TodoModel:
        todo = self.get_todo(todo_id)
        for field, value in data.model_dump().items():
            setattr(todo, field, value)
        return self.repo.save(todo)

    def delete_todo(self, todo_id: str) -> None:
        todo = self.get_todo(todo_id)
        self.repo.delete(todo)

    def mark_complete(self, todo_id: str) -> TodoModel:
        todo = self.get_todo(todo_id)
        todo.status = TodoStatus.COMPLETED
        return self.repo.save(todo)

    def mark_incomplete(self, todo_id: str) -> TodoModel:
        todo = self.get_todo(todo_id)
        todo.status = TodoStatus.PENDING
        return self.repo.save(todo)

    

