
from dataclasses import dataclass
from datetime import datetime

@dataclass
class StudentInfo:
    student_id : int
    student_name : str
    topic : str
    evaluate_mentor : str
    assessment_date: datetime


