from llm import llm

def chat_node(state):

    messages = state["messages"]

    response = llm.invoke(messages)

    return {
        "messages": [response]
    }