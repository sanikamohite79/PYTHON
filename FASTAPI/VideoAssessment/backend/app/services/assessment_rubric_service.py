from app.repositories.assessment_rubric_repository import (
    AssessmentRubricRepository
)


class AssessmentRubricService:

    def __init__(self):

        self.repository = AssessmentRubricRepository()

    # CREATE
    def create_assessment_rubric(self, rubric_data):

        return self.repository.create_assessment_rubric(
            rubric_data
        )

    # GET ALL
    def get_all_assessment_rubrics(self):

        return self.repository.get_all_assessment_rubrics()

    # GET BY ID
    def get_assessment_rubric_by_id(self, rubric_id: int):

        return self.repository.get_assessment_rubric_by_id(
            rubric_id
        )

    
    