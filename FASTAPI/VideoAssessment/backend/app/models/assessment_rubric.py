from dataclasses import dataclass


@dataclass
class AssessmentRubric:

    rubric_id: int
    parameter_name: str
    description: str