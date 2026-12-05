from fastapi import APIRouter

from app.controllers.assessment_rubric_controller import (
    AssessmentRubricController
)

from app.schemas.assessment_rubric_schema import (
    AssessmentRubricCreate,
    AssessmentRubricUpdate,
    AssessmentRubricResponse
)


router = APIRouter(
    prefix="/api/assessment-rubrics",
    tags=["Assessment Rubrics"]
)

controllers = AssessmentRubricController()


# CREATE
@router.post("/",response_model=AssessmentRubricResponse,status_code=201)
def create_assessment_rubric(rubric_data: AssessmentRubricCreate):

    return controllers.create_assessment_rubric( rubric_data)


# GET ALL
@router.get( "/",response_model=list[AssessmentRubricResponse])
def get_all_assessment_rubrics():

    return controllers.get_all_assessment_rubrics()


# GET BY ID
@router.get("/{rubric_id}",response_model=AssessmentRubricResponse)
def get_assessment_rubric_by_id(rubric_id: int):

    return controllers.get_assessment_rubric_by_id(rubric_id)



