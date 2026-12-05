
import pymysql

from app.models.student_assessment_scores import StudentAssessmentScores


class StudentAssessmentScoresRepository:

    # Database Connection
    def get_connection(self):

        return pymysql.connect(
            host="localhost",
            user="root",
            password="password",
            database="Video_Assisment",
            cursorclass=pymysql.cursors.DictCursor
        )

    # Create Assessment Scores
    def create_assessment_scores(self, scores_data):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    INSERT INTO student_assessment_scores
                    (
                        student_id,
                        score,
                        max_marks,
                        depth_of_understanding,
                        practical_demonstration,
                        problem_solving_ability,
                        content_composition,
                        storytelling_ability,
                        communication_skills,
                        presentation_and_confidence,
                        visual_and_video_quality,
                        ai_literacy_and_independent_thinking,
                        professionalism_and_audience_engagement
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,%s,%s)
                """

                values = (
                    scores_data.student_id,
                    scores_data.score,
                    scores_data.max_marks,
                    scores_data.depth_of_understanding,
                    scores_data.practical_demonstration,
                    scores_data.problem_solving_ability,
                    scores_data.content_composition,
                    scores_data.storytelling_ability,
                    scores_data.communication_skills,
                    scores_data.presentation_and_confidence,
                    scores_data.visual_and_video_quality,
                    scores_data.ai_literacy_and_independent_thinking,
                    scores_data.professionalism_and_audience_engagement
                )

                cursor.execute(sql, values)
                connection.commit()

                score_id = cursor.lastrowid

                return {
                    "id": score_id,
                    "student_id": scores_data.student_id,
                    "depth_of_understanding": scores_data.depth_of_understanding,
                    "practical_demonstration": scores_data.practical_demonstration,
                    "problem_solving_ability": scores_data.problem_solving_ability,
                    "content_composition": scores_data.content_composition,
                    "storytelling_ability": scores_data.storytelling_ability,
                    "communication_skills": scores_data.communication_skills,
                    "presentation_and_confidence": scores_data.presentation_and_confidence,
                    "visual_and_video_quality": scores_data.visual_and_video_quality,
                    "ai_literacy_and_independent_thinking": scores_data.ai_literacy_and_independent_thinking,
                    "professionalism_and_audience_engagement": scores_data.professionalism_and_audience_engagement
                }

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # Get All Assessment Scores
    def get_all_assessment_scores(self):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = "SELECT * FROM student_assessment_scores"

                cursor.execute(sql)

                rows = cursor.fetchall()

                scores = []

                for row in rows:

                    score = StudentAssessmentScores(**row)

                    scores.append(score)

                return scores

        finally:
            connection.close()

    # Get Assessment Scores By ID
    def get_assessment_scores_by_id(self, score_id: int):

        connection = self.get_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                    SELECT *
                    FROM student_assessment_scores
                    WHERE id = %s
                """

                cursor.execute(sql, (score_id,))

                row = cursor.fetchone()

                if row is None:
                    return None

                score = StudentAssessmentScores(**row)

                return score

        finally:
            connection.close()
