import sys
sys.path.append("./src")

from graph_builder import chatbot
from langchain_core.messages import HumanMessage

conversation = []

while True:

    user_message = input("Type here: ")

    if user_message.strip().lower() in ["exit", "quit", "bye"]:
        print("Goodbye!")
        break

    conversation.append(
        HumanMessage(content=user_message)
    )

    response = chatbot.invoke({
        "messages": conversation
    })

    ai_response = response["messages"][-1]

    print("AI:", ai_response.content)

    conversation.append(ai_response)