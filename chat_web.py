import importlib
import json
import os
import sys
import threading
import webbrowser
from flask import Flask, request, jsonify, render_template_string

# Simple adapter that mirrors logic from your desktop UI
class ChatAdapter:
    def __init__(self, module_name="class4"):
        self.module = None
        self.adapter = None
        try:
            self.module = importlib.import_module(module_name)
        except Exception as e:
            raise ImportError(f"Could not import module '{module_name}': {e}")

        # look for common callable names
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
        try:
            return self.adapter(message)
        except TypeError:
            try:
                return self.adapter(message, chat_history)
            except Exception as e:
                raise e
        except Exception as e:
            raise e

# Basic HTML + JS UI
INDEX_HTML = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <title>Web Chatbot UI</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 0; padding: 0; display:flex; height:100vh; }
    #app { margin:auto; width:720px; max-width:95%; }
    #messages { height:70vh; border:1px solid #ccc; padding:12px; overflow:auto; background:#fafafa; }
    .msg { margin:8px 0; }
    .user { color:#0b63ce; }
    .ai { color:#2d7a2d; }
    #composer { display:flex; margin-top:8px; }
    #text { flex:1; padding:8px; font-size:14px; }
    button { padding:8px 12px; margin-left:8px; }
  </style>
</head>
<body>
  <div id="app">
    <h3>Web Chatbot UI</h3>
    <div id="messages"></div>
    <div id="composer">
      <input id="text" placeholder="Type a message and press Enter" />
      <button id="send">Send</button>
    </div>
  </div>
<script>
const messages = document.getElementById('messages');
const text = document.getElementById('text');
const send = document.getElementById('send');

function append(sender, content) {
  const el = document.createElement('div');
  el.className = 'msg ' + (sender === 'You' ? 'user' : 'ai');
  el.textContent = sender + ': ' + content;
  messages.appendChild(el);
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage(msg) {
  append('You', msg);
  try {
    const res = await fetch('/api/chat', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({message: msg})
    });
    const data = await res.json();
    append('AI', data.reply || '');
  } catch (err) {
    append('System', 'Error: ' + err);
  }
}

send.addEventListener('click', () => {
  const v = text.value.trim();
  if (!v) return;
  text.value = '';
  sendMessage(v);
});
text.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') {
    e.preventDefault();
    send.click();
  }
});
</script>
</body>
</html>
"""

def detect_module_from_files():
    # prefer explicit arg, otherwise try common filenames
    if len(sys.argv) > 1:
        return sys.argv[1]
    candidates = ["class4.py", "claas4.py", "class7.py"]
    for fname in candidates:
        if os.path.exists(os.path.join(os.getcwd(), fname)):
            return os.path.splitext(fname)[0]
    return "class4"

def create_app(adapter):
    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template_string(INDEX_HTML)

    @app.route("/api/chat", methods=["POST"])
    def api_chat():
        payload = request.get_json(force=True)
        msg = payload.get("message", "")
        if not msg:
            return jsonify(reply=""), 200
        try:
            resp = adapter.send(msg)
            if resp is None:
                reply = ""
            elif hasattr(resp, "content"):
                reply = resp.content
            else:
                reply = str(resp)
            return jsonify(reply=reply), 200
        except Exception as e:
            return jsonify(reply=f"Error: {e}"), 500

    return app

def open_browser_later(url, delay=1.0):
    import platform
    def _open():
        try:
            if platform.system() == "Windows":
                try:
                    os.startfile(url)
                    return
                except Exception:
                    pass
            # fallback options
            try:
                webbrowser.open_new_tab(url)
            except Exception:
                webbrowser.open(url)
        except Exception:
            pass
    t = threading.Timer(delay, _open)
    t.daemon = True
    t.start()

def main():
    module_name = detect_module_from_files()
    try:
        adapter = ChatAdapter(module_name)
    except Exception as e:
        print("Failed to initialize adapter:", e)
        print("Run with: python chat_web.py <module_name> (module must be importable from this folder)")
        sys.exit(1)

    app = create_app(adapter)
    url = "http://127.0.0.1:5000/"
    open_browser_later(url, 1.0)
    # Run Flask (use 0.0.0.0 if you want external access)
    app.run(host="127.0.0.1", port=5000, debug=False)

if __name__ == "__main__":
    main()