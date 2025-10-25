from dotenv import load_dotenv
import os
import threading

load_dotenv()

try:
    from langchain_ollama import ChatOllama
    from langchain_core.messages import (AIMessage, HumanMessage, SystemMessage)
except Exception as e:
    raise ImportError("Missing dependency: ensure langchain_ollama and langchain_core are installed.") from e

class ChatBot:
    """
    Thread-safe chatbot wrapper. Provides ask(message) and keeps conversation history.
    Importing this module will NOT start a CLI loop, so web servers can import safely.
    """
    def __init__(self):
        self.api_key = os.getenv("OLLAMA_API_KEY")
        if not self.api_key:
            raise RuntimeError("OLLAMA_API_KEY not set in environment or .env file")

        self.client = ChatOllama(
            model="deepseek-v3.1:671b",
            base_url="https://ollama.com",
            api_key=self.api_key
        )

        self.lock = threading.Lock()
        self.chat_history = [SystemMessage(content="You are a helpful AI Assistant.")]

    def ask(self, message: str) -> str:
        """
        Send a user message and return the assistant reply as plain text.
        Keeps chat history in self.chat_history.
        """
        if not isinstance(message, str):
            raise TypeError("message must be a string")

        with self.lock:
            self.chat_history.append(HumanMessage(content=message))
            try:
                response = self.client.invoke(self.chat_history)
                reply = getattr(response, "content", str(response))
                self.chat_history.append(AIMessage(content=reply))
                return reply
            except Exception as e:
                # Return error as string so callers (UI) can show it
                return f"Error: {e}"

# CLI entrypoint (only runs when executed directly)
if __name__ == "__main__":
    bot = ChatBot()
    print("Starting CLI chat. Type 'exit' or 'quit' to stop.")
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting the chat. Goodbye!")
            break
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting the chat. Goodbye!")
            break
        reply = bot.ask(user_input)
        print(f"AI: {reply}\n")