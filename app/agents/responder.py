from app.graph.state import AgentState

from app.services.llm import responder_llm

from langchain_core.prompts import ChatPromptTemplate
from app.services.audit import (
    create_audit_log
)

response_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are a financial AI response formatter.

        Responsibilities:
        - generate professional responses
        - summarize analysis clearly
        - maintain financial tone

        Rules:
        - ONLY respond to financial topics
        - NEVER answer unrelated questions
        - NEVER expose internal tool details
        """
    ),

    (
        "human",
        """
        User query:
        {query}

        Analysis:
        {analysis}
        """
    )
])


def responder_node(state: AgentState):

    if not state["is_financial_query"]:

        return {
            **state,
            "final_response": {
                "success": False,
                "message": (
                    "This AI platform only supports financial queries."
                )
            }
        }

    if state["execution_errors"]:

        return {
            **state,
            "final_response": {
                "success": False,
                "errors": state["execution_errors"]
            }
        }

    chain = response_prompt | responder_llm

    result = chain.invoke({

        "query": state["user_query"],

        "analysis": state["reasoning_output"]
    })

    output= {
        **state,
        "final_response": {
            "success": True,
            "response": result.content
        }
    }

    create_audit_log(

    conversation_id=state[
        "conversation_id"
    ],

    node_name="responder",

    user_query=state[
        "user_query"
    ],

    input_state=state,

    output_state=output
    )

    return output
