from fastapi import APIRouter, Depends, Query, Response
from fastapi import status as http_status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.modules.todos.enums import TodoStatus, TodoPriority
from app.modules.todos.repository import TodoRepository
from app.modules.todos.schemas import (
    PaginatedTodosResponse,
    TodoCreate,
    TodoResponse,
    TodoUpdate,
)
from app.modules.todos.service import TodoService

router = APIRouter(prefix="/todos", tags=["Todos"])

def get_service(db:Session = Depends(get_db)) -> TodoService:
    return TodoService(TodoRepository(db))

@router.post(
    "",
    response_model=TodoResponse,
    status_code=http_status.HTTP_201_CREATED,
    summary="Create a new todo"
)
def create_todo(data: TodoCreate, service: TodoService = Depends(get_service)):
    return service.create_todo(data)

@router.get(
    "",
    response_model=PaginatedTodosResponse,
    summary="Get all Todos"
)
def list_todos(
    status: TodoStatus | None = None,
    priority: TodoPriority | None = None,
    search: str | None = None,
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    service: TodoService = Depends(get_service)
):
    return service.list_todos(status, priority, search, page, limit)

@router.get("/{todo_id}", response_model=TodoResponse, summary="Get a Todo by Id")
def get_todo(todo_id: str, service: TodoService = Depends(get_service)):
    return service.get_todo(todo_id)

@router.put("/{todo_id}", response_model=TodoResponse, summary="Update a Todo by Id")
def update_todo(
    todo_id: str, data:TodoUpdate, service: TodoService = Depends(get_service)
):
    return service.update_todo(todo_id, data)

@router.delete("/{todo_id}", summary="Delete a Todo by Id",status_code=http_status.HTTP_204_NO_CONTENT )
def delete_todo(
    todo_id: str,
    service: TodoService = Depends(get_service)
):
    service.delete_todo(todo_id)
    return Response(status_code=http_status.HTTP_204_NO_CONTENT)

@router.patch(
    "/{todo_id}/incomplete",
    response_model=TodoResponse,
    summary="Mark as Pending"
)
def incomplete_todo(todo_id: str, service: TodoService = Depends(get_service)):
    return service.mark_incomplete(todo_id)