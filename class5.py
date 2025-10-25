from dotenv import load_dotenv
import os
from langchain_ollama import ChatOllama
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferMemory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory


load_dotenv()

ollama_api_key = os.getenv("OLLAMA_API_KEY")

# ✅ Initialize Ollama LLM (cloud)
llm = ChatOllama(
    model="deepseek-v3.1:671b",
    base_url="https://ollama.com",
    api_key=ollama_api_key
)

# ✅ Create prompt template with memory placeholder
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant that remembers context."),
    MessagesPlaceholder(variable_name="history"),  # memory slot
    ("human", "{input}")
])

# ✅ Build runnable chain
chain = prompt | llm

# ✅ Store chat history in memory (in RAM)
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

# ✅ Wrap with message history
conversation = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history",
)

# 🗨️ Interactive loop
session_id = "mustapha_session"

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    result = conversation.invoke(
        {"input": user_input},
        config={"configurable": {"session_id": session_id}},
    )
    print(f"AI: {result.content}\n")
