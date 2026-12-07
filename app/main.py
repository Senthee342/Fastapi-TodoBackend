from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import register_exception_handler
from app.middleware.logging import LoggingMiddleware
from app.modules.todos.controller import router as todos_router


app = FastAPI(
    title=settings.APP_NAME,
    description="A small Todo management backend built with Fastapi, SqlAlchemy and MySQL.",
    version="1.0.0",
)

app.add_middleware(LoggingMiddleware)
register_exception_handler(app)
app.include_router(todos_router)

@app.get("/")
def greetUser():
    return "Hello World!"