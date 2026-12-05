from pydantic import BaseModel, ConfigDict
from typing import Optional


class ResultCreate(BaseModel):

    student_id: int
    total_score: int
    result_title: str
    mentor_feedback: Optional[str] = None


class ResultUpdate(BaseModel):

    total_score: Optional[int] = None
    result_title: Optional[str] = None
    mentor_feedback: Optional[str] = None


class ResultResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    result_id: int
    student_id: int
    total_score: int
    result_title: str
    mentor_feedback: Optional[str] = None