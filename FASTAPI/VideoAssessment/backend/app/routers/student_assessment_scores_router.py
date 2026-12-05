
from fastapi import APIRouter

from app.controllers.student_assessment_scores_controller import ( StudentAssessmentScoresController)

from app.schemas.student_assessment_scores_schema import ( StudentAssessmentScoresCreate)


router = APIRouter(
    prefix="/api/student-assessment-scores",
    tags=["Student Assessment Scores"]
)

controllers = StudentAssessmentScoresController()

# Create Assessment Scores
@router.post("/")
def create_assessment_scores(scores_data: StudentAssessmentScoresCreate):
    return controllers.create_assessment_scores(scores_data)


# Get All Assessment Scores
@router.get("/")
def get_all_assessment_scores():
    return controllers.get_all_assessment_scores()


# Get Assessment Scores By ID
@router.get("/{score_id}")
def get_assessment_scores_by_id(score_id: int):
    return controllers.get_assessment_scores_by_id(score_id)

