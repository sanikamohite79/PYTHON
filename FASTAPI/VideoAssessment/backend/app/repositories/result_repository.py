
import pymysql


class ResultRepository:

    # Database Connection
    def get_connection(self):

        return pymysql.connect(
            host="localhost",
            user="root",
            password="password",
            database="Video_Assisment",
            cursorclass=pymysql.cursors.DictCursor
        )

    # Create Result
    def create_result(self, result_data):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    INSERT INTO result
                    (
                        student_id,
                        total_score,
                        result_title,
                        mentor_feedback
                    )
                    VALUES (%s, %s, %s, %s)
                """

                values = (
                    result_data.student_id,
                    result_data.total_score,
                    result_data.result_title,
                    result_data.mentor_feedback
                )

                cursor.execute(sql, values)

                connection.commit()

                result_id = cursor.lastrowid

                return self.get_result_by_id(result_id)

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # Get Result By ID
    def get_result_by_id(self, result_id):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    SELECT *
                    FROM result
                    WHERE result_id = %s
                """

                cursor.execute(sql, (result_id,))

                return cursor.fetchone()

        finally:
            connection.close()

    # Get Result By Student ID
    def get_result_by_student_id(self, student_id):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    SELECT *
                    FROM result
                    WHERE student_id = %s
                    ORDER BY result_id DESC
                """

                cursor.execute(sql, (student_id,))

                return cursor.fetchall()

        finally:
            connection.close()

    # Get All Results
    def get_all_results(self):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    SELECT *
                    FROM result
                    ORDER BY result_id DESC
                """

                cursor.execute(sql)

                return cursor.fetchall()

        finally:
            connection.close()

    # Update Result
    def update_result(self, result_id, result_data):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    UPDATE result
                    SET
                        total_score = %s,
                        result_title = %s,
                        mentor_feedback = %s
                    WHERE result_id = %s
                """

                values = (
                    result_data.total_score,
                    result_data.result_title,
                    result_data.mentor_feedback,
                    result_id
                )

                cursor.execute(sql, values)

                connection.commit()

            return self.get_result_by_id(result_id)

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # Delete Result
    def delete_result(self, result_id):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    DELETE FROM result
                    WHERE result_id = %s
                """

                cursor.execute(sql, (result_id,))

                connection.commit()

                return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()
