import pymysql

from app.models.assessment_rubric import AssessmentRubric


class AssessmentRubricRepository:

    def get_connection(self):

        return pymysql.connect(
            host="localhost",
            user="root",
            password="password",
            database="Video_Assisment",
            cursorclass=pymysql.cursors.DictCursor
        )

    # CREATE RUBRIC
    def create_assessment_rubric(self, rubric_data):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    INSERT INTO assessment_rubric
                    (
                        parameter_name,
                        description
                    )
                    VALUES (%s, %s)
                """

                values = (
                    rubric_data.parameter_name,
                    rubric_data.description
                )

                cursor.execute(sql, values)

                connection.commit()

                rubric_id = cursor.lastrowid

                return AssessmentRubric(
                    rubric_id=rubric_id,
                    parameter_name=rubric_data.parameter_name,
                    description=rubric_data.description
                )

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # GET ALL RUBRICS
    def get_all_assessment_rubrics(self):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    SELECT
                        rubric_id,
                        parameter_name,
                        description
                    FROM assessment_rubric
                """

                cursor.execute(sql)

                rows = cursor.fetchall()

                return [
                AssessmentRubric(
                    rubric_id=row["rubric_id"],
                    parameter_name=row["parameter_name"],
                    description=row["description"]
                )
                for row in rows
            ]


        finally:
            connection.close()

    # GET RUBRIC BY ID
    def get_assessment_rubric_by_id(self, rubric_id: int):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    SELECT
                        rubric_id,
                        parameter_name,
                        description
                    FROM assessment_rubric
                    WHERE rubric_id = %s
                """

                cursor.execute(sql, (rubric_id,))

                row = cursor.fetchone()

                if row is None:
                    return None

                return AssessmentRubric(**row)

        finally:
            connection.close()

   
   