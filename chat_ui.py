import importlib
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox

class ChatAdapter:
    def __init__(self, module_name="class4"):
        self.module = None
        self.adapter = None
        try:
            self.module = importlib.import_module(module_name)
        except Exception as e:
            raise ImportError(f"Could not import module '{module_name}': {e}")

        # Try common callable names in class4.py
        if hasattr(self.module, "ask") and callable(getattr(self.module, "ask")):
            self.adapter = getattr(self.module, "ask")
        elif hasattr(self.module, "get_response") and callable(getattr(self.module, "get_response")):
            self.adapter = getattr(self.module, "get_response")
        elif hasattr(self.module, "chat") and callable(getattr(self.module, "chat")):
            self.adapter = getattr(self.module, "chat")
        elif hasattr(self.module, "ChatBot"):
            ChatBot = getattr(self.module, "ChatBot")
            try:
                bot = ChatBot()
                if hasattr(bot, "ask") and callable(getattr(bot, "ask")):
                    self.adapter = bot.ask
                elif hasattr(bot, "get_response") and callable(getattr(bot, "get_response")):
                    self.adapter = bot.get_response
            except Exception:
                pass

        if self.adapter is None:
            raise AttributeError(
                "No supported chat function found in module. Expected one of: "
                "'ask', 'get_response', 'chat', or a 'ChatBot' class with 'ask'/'get_response'."
            )

    def send(self, message, chat_history=None):
        # Adapter might accept one or two arguments; try both safely.
        try:
            return self.adapter(message)
        except TypeError:
            try:
                return self.adapter(message, chat_history)
            except Exception as e:
                raise e
        except Exception as e:
            raise e

class ChatUI:
    def __init__(self, adapter: ChatAdapter):
        self.adapter = adapter
        self.root = tk.Tk()
        self.root.title("Chatbot UI")
        self.root.geometry("600x500")

        self.chat_display = scrolledtext.ScrolledText(self.root, state="disabled", wrap=tk.WORD)
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        entry_frame = tk.Frame(self.root)
        entry_frame.pack(fill=tk.X, padx=8, pady=(0,8))

        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(entry_frame, textvariable=self.input_var)
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,8))
        self.input_entry.bind("<Return>", self.on_send)

        send_btn = tk.Button(entry_frame, text="Send", command=self.on_send)
        send_btn.pack(side=tk.LEFT)

        clear_btn = tk.Button(self.root, text="Clear", command=self.clear_chat)
        clear_btn.pack(side=tk.LEFT, padx=8, pady=(0,8))

        exit_btn = tk.Button(self.root, text="Exit", command=self.root.quit)
        exit_btn.pack(side=tk.RIGHT, padx=8, pady=(0,8))

        self.lock = threading.Lock()

    def append_message(self, sender, message):
        self.chat_display.configure(state="normal")
        self.chat_display.insert(tk.END, f"{sender}: {message}\n\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see(tk.END)

    def on_send(self, event=None):
        message = self.input_var.get().strip()
        if not message:
            return
        self.input_var.set("")
        self.append_message("You", message)
        threading.Thread(target=self._send_thread, args=(message,), daemon=True).start()

    def _send_thread(self, message):
        try:
            response = self.adapter.send(message)
            if response is None:
                response = ""
            # If response is an object with .content, use it
            if hasattr(response, "content"):
                content = response.content
            else:
                content = str(response)
            self.append_message("AI", content)
        except Exception as e:
            self.append_message("System", f"Error: {e}")

    def clear_chat(self):
        self.chat_display.configure(state="normal")
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.configure(state="disabled")

    def run(self):
        self.root.mainloop()

def main():
    try:
        adapter = ChatAdapter("class4")
    except Exception as e:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Initialization Error", str(e))
        return

    ui = ChatUI(adapter)
    ui.run()

if __name__ == "__main__":
    main()