from dataclasses import dataclass


@dataclass
class StudentAssessmentScores:

    id: int
    student_id: int
    
    rubric_id: int
    score: int
    max_marks: int

    depth_of_understanding: int
    practical_demonstration: int
    problem_solving_ability: int
    content_composition: int
    storytelling_ability: int
    communication_skills: int
    presentation_and_confidence: int
    visual_and_video_quality: int
    ai_literacy_and_independent_thinking: int
    professionalism_and_audience_engagement: int