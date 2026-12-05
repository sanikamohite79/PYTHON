from dataclasses import dataclass
from typing import Optional


@dataclass
class Result:

    result_id: int
    student_id: int
    total_score: int
    result_title: str
    mentor_feedback: Optional[str] = None