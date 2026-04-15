from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#In-memory database(temp storage), here my database will be used in future projects

students = {}

#Schema (data structure)
class Student(BaseModel):
    name : str
    age  : int
    course: str
    
#Beginning with CRUD operations
#1.Create
@app.post("/students/{student_id}")
def create_stud(student_id: int, student: Student):
    if student_id in students:
        return{"error:Student already exists"}
    
    students[student_id] = student

#2. Read all
@app.get("/students")
def get_students():
    return students

#3.Read one
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        return  {"error":"Student not found"}
    return students[student_id]
    
    
    
#Update
@app.put("/students/{student_id}")
def update_student(student_id:int, student:Student):
    if student_id not in students:
        return{"Error": "student not found"}
    
    students[student_id] = student
    return{"message": "Student updated", "data": student}

#Delete 
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return{"error": "Student not found"}
    
    del students[student_id]
    return {"message": "Student deleted"}


