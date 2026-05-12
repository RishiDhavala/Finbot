from app.graph.state import AgentState
from app.schemas.output_schemas import PlannerOutput

from app.services.llm import planner_llm

from langchain_core.prompts import ChatPromptTemplate
from app.services.audit import (
    create_audit_log
)


planner_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are a financial AI planner.

        Your ONLY responsibility is:
        - determine if the query is financial
        - determine required tools
        - determine intent

        You MUST reject:
        - coding questions
        - political questions
        - general knowledge
        - entertainment
        - health advice
        - unrelated topics

        Available tools:
        - get_revenue
        - get_expenses

        Return structured output only.
        """
    ),

    ("human", "{query}")
])


structured_planner = planner_llm.with_structured_output(
    PlannerOutput
)


def planner_node(state: AgentState):

    chain = planner_prompt | structured_planner

    result = chain.invoke({
        "query": state["user_query"]
    })

    output = {

    **state,

    "is_financial_query":
        result.is_financial_query,

    "intent":
        result.intent,

    "requires_tools":
        result.requires_tools,

    "selected_tools":
        result.selected_tools
    }

    create_audit_log(

    conversation_id=state[
        "conversation_id"
    ],

    node_name="planner",

    user_query=state[
        "user_query"
    ],

    input_state=state,

    output_state=output
    )



    return output