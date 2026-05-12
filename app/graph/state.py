from typing import TypedDict, Dict, Any, List


class AgentState(TypedDict):
    conversation_id: str
    # User input
    user_query: str

    # Planner
    is_financial_query:bool
    intent: str
    requires_tools: bool
    selected_tools: List[str]

    # Security
    approved_tools: List[str]
    blocked_reason: str


    # Executor
    tool_results: Dict[str, Any]
    execution_errors: List[str]

    # Reasoning
    reasoning_output: str

    # Final
    final_response: str

    conversation_id: str