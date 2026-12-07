from enum import Enum 

class TodoStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"

class TodoPriority(str, Enum):
    Low="low"
    Medium="medium"
    HIGH="high"

