from app.graph.state import AgentState
from app.mcp.mock_tools import TOOLS
from app.services.audit import (
    create_audit_log
)
import time


def executor_node(state: AgentState):

    results = {}
    errors = []

    selected_tools = state.get("selected_tools", [])

    for tool_name in selected_tools:

        tool = TOOLS.get(tool_name)

        if not tool:
            errors.append(f"Tool not found: {tool_name}")
            continue

        try:

            start = time.time()

            result = tool()

            latency = round(time.time() - start, 3)

            results[tool_name] = {
                "success": True,
                "latency": latency,
                "data": result
            }

        except Exception as e:

            errors.append(
                f"{tool_name}: {str(e)}"
            )

    output={
        **state,
        "tool_results": results,
        "execution_errors": errors
    }
    create_audit_log(

    conversation_id=state[
        "conversation_id"
    ],

    node_name="executor",

    user_query=state[
        "user_query"
    ],

    input_state=state,

    output_state=output
)


    return output