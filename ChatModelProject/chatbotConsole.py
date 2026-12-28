from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0
)

chat_history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    chat_history.append(HumanMessage(content=user_input))

    print("\n--- Sending History ---")
    for msg in chat_history:
        print(type(msg).__name__, ":", msg.content)
 
    result = model.invoke(chat_history)

    chat_history.append(result)

    print("\nAI:", result.text)