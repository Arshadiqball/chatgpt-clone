"""ChatGPT clone with saved chats and streaming replies."""
from __future__ import annotations
from dataclasses import dataclass, field

@dataclass
class Message:
    role: str
    content: str

@dataclass
class Conversation:
    title: str = "New chat"
    messages: list[Message] = field(default_factory=list)

    def add(self, role: str, content: str) -> Message:
        if role not in {"system", "user", "assistant"}:
            raise ValueError("role must be system, user, or assistant")
        text = str(content).strip()
        if not text:
            raise ValueError("content required")
        if role == "user" and self.title == "New chat":
            self.title = text[:48]
        item = Message(role, text)
        self.messages.append(item)
        return item

def stream_text(text: str, size: int = 16) -> list[str]:
    if size < 1:
        raise ValueError("chunk size must be positive")
    body = str(text)
    return [body[i:i + size] for i in range(0, len(body), size)] or [""]

def escape_text(text: str) -> str:
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

class ChatApp:
    def __init__(self) -> None:
        self.conversations: dict[str, Conversation] = {}

    def new_chat(self, chat_id: str) -> Conversation:
        key = chat_id.strip()
        if not key:
            raise ValueError("chat id required")
        if key in self.conversations:
            raise ValueError("chat already exists")
        self.conversations[key] = Conversation()
        return self.conversations[key]

    def ask(self, chat_id: str, prompt: str, reply) -> list[str]:
        chat = self.conversations[chat_id]
        chat.add("user", prompt)
        chunks = stream_text(reply(prompt))
        chat.add("assistant", "".join(chunks))
        return chunks

def main() -> None:
    app = ChatApp()
    app.new_chat("demo")
    print("".join(app.ask("demo", "What is a ChatGPT clone?", lambda p: "A chat app you run yourself: " + p.strip())))

if __name__ == "__main__":
    main()
