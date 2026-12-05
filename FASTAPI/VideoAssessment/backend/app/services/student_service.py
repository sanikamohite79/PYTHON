from app.repositories.student_repository import StudentRepository

class  StudentService:

    def __init__(self):
        self.repository = StudentRepository()

    #create Student

    def create_student(self, student_data):
        student = self.repository.create(student_data)
        return student

#get_all students
    def get_all_students(self):
       students = self.repository.get_all()
       return students

 # Get Student By ID
    def get_student_by_id(self, student_id: int):
        student = self.repository.get_by_id(student_id)
        if student is None:
            return None
        return student       

#update students
    def update_student(self, student_id,student_data):
        student = self.repository.update(
            student_id,
            student_data 
        )
        if student is None:
           return None

        return student

