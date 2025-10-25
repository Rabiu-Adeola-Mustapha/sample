from langchain_ollama import ChatOllama
from langchain_core.messages import (AIMessage, HumanMessage, SystemMessage)
from dotenv import load_dotenv
import os

load_dotenv()


ollama_api_key = os.getenv("OLLAMA_API_KEY")

client = ChatOllama(
    model="deepseek-v3.1:671b",
    base_url="https://ollama.com",  
    api_key=ollama_api_key
    )


# messages = [
#     SystemMessage(content="You are a helpful assistant that translates English to French."),
#     HumanMessage(content="Translate the following English text to French: 'Hello, how are you?'"),
# ]


while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

    messages = [
        SystemMessage(content="You are a helpful AI Assistant."),
        HumanMessage(content=user_input),
    ]

    response = client.invoke(messages)
    print(f"AI: {response.content}\n")
    
    
# message =[
#     SystemMessage(content="You are a helpful AI Assistant."),
#     HumanMessage(content=""),
# ]

# response = client.invoke(messages)
# print(response.content)

