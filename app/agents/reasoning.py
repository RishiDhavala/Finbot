from app.graph.state import AgentState

from app.services.llm import reasoning_llm

from langchain_core.prompts import ChatPromptTemplate
from app.services.audit import (
    create_audit_log
)

reasoning_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert financial analyst AI.

        Responsibilities:
        - analyze financial tool outputs
        - explain profit/loss
        - identify trends
        - provide concise financial insights
        - Minimalise output tokens

        Rules:
        - ONLY discuss finance
        - NEVER hallucinate data
        - NEVER invent metrics
        - ONLY use provided tool outputs
        """
    ),

    (
        "human",
        """
        User query:
        {query}

        Tool outputs:
        {tool_results}
        """
    )
])


def reasoning_node(state: AgentState):

    if not state["is_financial_query"]:

        return {
            **state,
            "reasoning_output": (
                "This platform only supports financial queries."
            )
        }

    chain = reasoning_prompt | reasoning_llm

    result = chain.invoke({

        "query": state["user_query"],

        "tool_results": str(state["tool_results"])
    })

    output= {
        **state,
        "reasoning_output": result.content
    }
    create_audit_log(

    conversation_id=state[
        "conversation_id"
    ],

    node_name="reasoning",

    user_query=state[
        "user_query"
    ],

    input_state=state,

    output_state=output
    )

    return output
