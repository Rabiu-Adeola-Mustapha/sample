from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from dotenv import load_dotenv
import os
load_dotenv()

#api_key = os.getenv("OLLAMA_API_KEY")


chatbot = ChatOllama(
    model="deepseek-v3.1:671b",
    base_url="https://ollama.com",
    api_key="8dd459901eee4f17a0dcfa77e105141c.Azotvw1Azmd1sQSsj99Gx-tn"
    
)




while True:
    user_input = input("You: ")
    
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break
    
    messages = [
    SystemMessage(content="You are a helpful AI Assistant."),
    HumanMessage(content=user_input)
  ]
    
    response = chatbot.invoke(messages)
    print(f"AI: {response.content}\n")
    
    


