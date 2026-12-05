from fastapi import APIRouter
from app.controllers.student_controller import StudentController
from app.schemas.student_schema import StudentCreate

router = APIRouter(prefix= "/api/students",tags=["Students"])
controllers = StudentController()

#create Students
@router.get("/")
def get_all_students():
    return controllers.get_all_students()

# Get Student By ID
@router.get("/{student_id}")
def get_student_by_id(student_id: int):
    return controllers.get_student_by_id(student_id)


#Update Student
@router.put("/{student_id}")
def update_student(student_id:int, student_data: StudentCreate):
    return controllers.update_student(student_id,student_data)   