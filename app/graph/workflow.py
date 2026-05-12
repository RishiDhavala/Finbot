from langgraph.graph import StateGraph, END

from app.graph.state import AgentState

from app.agents.planner import planner_node
from app.agents.executor import executor_node
from app.agents.reasoning import reasoning_node
from app.agents.responder import responder_node
from app.agents.security import security_node


workflow = StateGraph(AgentState)

workflow.add_node("planner", planner_node)
workflow.add_node("executor", executor_node)
workflow.add_node("reasoning", reasoning_node)
workflow.add_node("responder", responder_node)
workflow.add_node(
    "security",
    security_node
)


workflow.set_entry_point("planner")
workflow.add_edge(
    "planner",
    "security"
)

workflow.add_edge(
    "security",
    "executor"
)

workflow.add_edge("executor", "reasoning")
workflow.add_edge("reasoning", "responder")
workflow.add_edge("responder", END)

graph = workflow.compile()