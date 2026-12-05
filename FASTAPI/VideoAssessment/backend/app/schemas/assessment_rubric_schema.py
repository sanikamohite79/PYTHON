from pydantic import BaseModel, ConfigDict
from typing import Optional


class AssessmentRubricCreate(BaseModel):
    parameter_name: str
    description: Optional[str] = None


class AssessmentRubricUpdate(BaseModel):
    parameter_name: str
    description: Optional[str] = None


class AssessmentRubricResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    rubric_id: int
    parameter_name: str
    description: Optional[str] = None