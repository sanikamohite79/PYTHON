from datetime import datetime
from pydantic import BaseModel, Field


class StudentCreate(BaseModel):

    student_id: int

    student_name: str = Field( ...,min_length=1,max_length=100)

    topic: str = Field( ...,min_length=1,max_length=100)

    evaluate_mentor: str = Field(...,min_length=1,max_length=100)

    assessment_date: datetime