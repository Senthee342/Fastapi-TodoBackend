from fastapi import FastAPI, Request 
from fastapi.responses import JSONResponse

class TodoNotFound(Exception):
    def __init__(self, todo_id: int):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} not found.")

def register_exception_handler(app: FastAPI):
    @app.exception_handler(TodoNotFound)
    async def todo_not_found_handler(request: Request, exc: TodoNotFound):
        return JSONResponse(status_code=404, content={"message": str(exc)})