from langgraph.graph import StateGraph

workflow = StateGraph(dict)


def chatbot_node(state):

    state['result'] = "Workflow Running"

    return state

workflow.add_node("chatbot", chatbot_node)

workflow.set_entry_point("chatbot")

app = workflow.compile()