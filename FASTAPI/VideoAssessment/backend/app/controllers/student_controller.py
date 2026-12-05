from fastapi import HTTPException
from app.services.student_service import StudentService

class StudentController:
    def __init__(self):
        self.service = StudentService()

    #create student
    def create_student(self, student_data):
        student= self.service.create_student(student_data)

        return{"message":"Student created successfully",
               "data":student
        }  

     # Get Student By ID
    def get_student_by_id(self, student_id: int):
        student = self.service.get_student_by_id(student_id)
        if student is None:
            raise HTTPException(status_code=404, detail="Student not found" )
        return {
            "message": "Student fetched successfully",
            "data": student
        }      

    #get all student
    def get_all_students(self):
         students = self.service.get_all_students()

         return{"message": "Students fetched successfully",
            "data": students
        }  

    #update student
    def update_student(self,student_id,student_data):
        student = self.service.update_student(student_id,student_data)
        if student is None:
            raise HTTPException(status_code=404,detail="Student not found")

            return{"message": "Student updated successfully",
            "data": student
            }     