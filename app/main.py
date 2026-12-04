from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def greetUser():
    return "Hello World!"