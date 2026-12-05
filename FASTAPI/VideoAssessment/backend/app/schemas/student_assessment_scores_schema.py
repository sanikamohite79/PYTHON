
from pydantic import BaseModel, ConfigDict, Field


class StudentAssessmentScoresCreate(BaseModel):

    student_id: int
    score: int
    max_marks: int

    depth_of_understanding: int = Field(ge=0, le=100)

    practical_demonstration: int = Field(ge=0, le=100)

    problem_solving_ability: int = Field(ge=0, le=100)

    content_composition: int = Field(ge=0, le=100)

    storytelling_ability: int = Field(ge=0, le=100)

    communication_skills: int = Field(ge=0, le=100)

    presentation_and_confidence: int = Field(ge=0, le=100)

    visual_and_video_quality: int = Field(ge=0, le=100)

    ai_literacy_and_independent_thinking: int = Field(ge=0, le=100)

    professionalism_and_audience_engagement: int = Field(ge=0, le=100)


class StudentAssessmentScoresResponse(StudentAssessmentScoresCreate):

    id: int

#model_config = ConfigDict(from_attributes=True)