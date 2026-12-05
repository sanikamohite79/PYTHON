
from fastapi import HTTPException

from app.services.student_assessment_scores_service import (StudentAssessmentScoresService)


class StudentAssessmentScoresController:

    def __init__(self):

        self.service = StudentAssessmentScoresService()

    # Create Assessment Scores
    def create_assessment_scores(self, scores_data):
        scores = self.service.create_assessment_scores(scores_data)
        return {
            "message": "Assessment scores created successfully",
            "data": scores
        }

    # Get All Assessment Scores
    def get_all_assessment_scores(self):
        scores = self.service.get_all_assessment_scores()
        return {
            "message": "Assessment scores fetched successfully",
            "data": scores
        }

    # Get Assessment Scores By ID
    def get_assessment_scores_by_id(self, score_id: int):
        scores = self.service.get_assessment_scores_by_id(score_id)
        if scores is None:
            raise HTTPException(status_code=404, detail="Assessment scores not found" )
        return {
            "message": "Assessment scores fetched successfully",
            "data": scores
        }

   
   