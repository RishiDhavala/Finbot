from pydantic import BaseModel
from typing import List


class PlannerOutput(BaseModel):

    is_financial_query: bool

    intent: str

    requires_tools: bool

    selected_tools: List[str]