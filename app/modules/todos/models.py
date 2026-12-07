from pydantic import BaseModel 
from datetime import datetime

from sqlalchemy import CHAR, DateTime, Enum, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.modules.todos.enums import TodoPriority, TodoStatus

import uuid

def enum_values(enum_class):
    return [item.value for item in enum_class]

class TodoModel(Base):
    __tablename__ = "todos"

    id: Mapped[uuid.UUID] = mapped_column(
        CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[TodoStatus] = mapped_column(
        Enum(TodoStatus, values_callable=enum_values), 
        default=TodoStatus.PENDING, 
        nullable=False
    )
    priority: Mapped[TodoPriority] = mapped_column(
        Enum(TodoPriority, values_callable=enum_values),
        default=TodoPriority.Medium,
        nullable=False
    )
    due_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
