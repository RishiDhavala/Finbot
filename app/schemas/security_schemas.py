from pydantic import BaseModel
from typing import List


class SecurityAssessment(BaseModel):

    is_safe: bool

    risk_level: str

    detected_issues: List[str]

    reasoning: str