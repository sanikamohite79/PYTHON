from fastapi import HTTPException

from app.services.assessment_rubric_service import (
    AssessmentRubricService
)


class AssessmentRubricController:

    def __init__(self):

        self.service = AssessmentRubricService()

    # CREATE
    def create_assessment_rubric(self, rubric_data):
        return self.service.create_assessment_rubric( rubric_data)

    # GET ALL
    def get_all_assessment_rubrics(self):
        return self.service.get_all_assessment_rubrics()

    # GET BY ID
    def get_assessment_rubric_by_id(self, rubric_id: int):
        rubric = self.service.get_assessment_rubric_by_id( rubric_id)

        if rubric is None:
            raise HTTPException(status_code=404,  detail="Assessment rubric not found" )
        return rubric

   
   