
from app.repositories.student_assessment_scores_repository import (
    StudentAssessmentScoresRepository
)


class StudentAssessmentScoresService:

    def __init__(self):
        self.repository = StudentAssessmentScoresRepository()

    # Create Assessment Scores
    def create_assessment_scores(self, scores_data):
        return self.repository.create_assessment_scores(scores_data)

    # Get All Assessment Scores
    def get_all_assessment_scores(self):
        scores = self.repository.get_all_assessment_scores()
        return scores

    # Get Assessment Scores By ID
    def get_assessment_scores_by_id(self, score_id: int):
        scores = self.repository.get_assessment_scores_by_id(score_id)

        if scores is None:
            return None

        return scores

    # Update Assessment Scores
    # Add this method when the repository update method is ready.
