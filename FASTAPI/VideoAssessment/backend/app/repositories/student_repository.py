
import pymysql

from app.models.student_info import StudentInfo


class StudentRepository:

    # Database Connection
    def get_connection(self):

        return pymysql.connect(
            host="localhost",
            user="root",
            password="password",
            database="Video_Assisment",
            cursorclass=pymysql.cursors.DictCursor
        )

    # Create Student
    def create(self, student_data):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    INSERT INTO student_info
                    (student_name, topic, evaluate_mentor, assessment_date)
                    VALUES (%s, %s, %s, %s)
                """
                values = (
                    student_data.student_name,
                    student_data.topic,
                    student_data.evaluate_mentor,
                    student_data.assessment_date
                )

                cursor.execute(sql, values)
                connection.commit()
                student_id = cursor.lastrowid
                return StudentInfo(
                    student_id=student_id,
                    student_name=student_data.student_name,
                    topic=student_data.topic,
                    evaluate_mentor=student_data.evaluate_mentor,
                    assessment_date=student_data.assessment_date
                )
        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # Get Student By ID
    def get_by_id(self, student_id: int):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    SELECT *
                    FROM student_info
                    WHERE student_id = %s
                """

                cursor.execute(sql, (student_id,))

                row = cursor.fetchone()

                if row is None:
                    return None

                student = StudentInfo(**row)

                return student

        finally:
            connection.close()        

    # Get All Students
    def get_all(self):
        
        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:
                sql = "SELECT * FROM student_info"
                cursor.execute(sql)
                rows = cursor.fetchall()
                students = []
                for row in rows:
                    student = StudentInfo(**row)
                    students.append(student)
                return students

        finally:
            connection.close()

    # Update Student
    def update(self, student_id: int, student_data):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:
                sql = """
                    UPDATE student_info
                    SET student_name = %s,
                        topic = %s,
                        evaluate_mentor = %s,
                        assessment_date = %s
                    WHERE student_id = %s
                """
                values = (
                    student_data.student_name,
                    student_data.topic,
                    student_data.evaluate_mentor,
                    student_data.assessment_date,
                    student_id
                )

                cursor.execute(sql, values)

                if cursor.rowcount == 0:
                    connection.rollback()
                    return None
                connection.commit()

                return {
                    "message": "Student updated successfully",
                    "student_id": student_id
                }

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()
