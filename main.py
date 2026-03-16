from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()
@app.get("/")
def read_root():
    return {"message": "Hello world!"}

@app.get("/greet")
def greet():
    return{"message": "hello sameer"}

@app.get("/greet/{name}")
def greet_name(name: str , age:Optional [int]= None):
    if age is None:
        return {"message": f"hello {name}"}
    return {"message": f"hello {name}, you are {age} years old"}

class student(BaseModel):
    name: str
    age: int
    roll: int
@app.post("/create_student")
def create_student(student: student):
    return {
        "name": student.name,
        "age": student.age,
        "roll": student.roll
    }