from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.modules.todos.enums import TodoPriority, TodoStatus
from app.modules.todos.models import TodoModel


class TodoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, todo: TodoModel) -> TodoModel:
        self.db.add(todo)
        self.db.commit()
        self.db.refresh(todo)
        return todo

    def get_by_id(self, todo_id: str) -> TodoModel | None:
        return self.db.get(TodoModel, todo_id)

    def list(
        self,
        status: TodoStatus | None = None,
        priority: TodoPriority | None = None,
        search: str | None = None,
        offset: int = 0,
        limit: int = 10,
    ) -> tuple[list[TodoModel], int]:
        query = select(TodoModel)

        if status:
            query = query.where(TodoModel.status == status)

        if priority:
            query = query.where(TodoModel.priority == priority)

        if search:
            pattern = f"%{search}%"
            query = query.where(
                or_(
                    TodoModel.title.ilike(pattern),
                    TodoModel.description.ilike(pattern),
                )
            )

        # count after filters, before offset/limit
        total = self.db.scalar(select(func.count()).select_from(query.subquery()))

        query = query.order_by(TodoModel.created_at.desc()).offset(offset).limit(limit)
        items = list(self.db.scalars(query).all())
        return items, total

    def save(self, todo: TodoModel) -> TodoModel:
        self.db.commit()
        self.db.refresh(todo)
        return todo

    def delete(self, todo: TodoModel) -> None:
        self.db.delete(todo)
        self.db.commit()