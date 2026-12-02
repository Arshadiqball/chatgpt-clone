# ChatGPT Clone

A ChatGPT clone you can read in one file: conversations, streaming chunks, and saved history.

People look this up as `chatgpt clone github` when they want source code they can run, read, and change.

## Features

- Create chats and append system, user, and assistant turns.
- Stream a reply in chunks, then store the full message.
- The first user message becomes the chat title.
- HTML in text is escaped before you render it.

## Quick start

```bash
python chatgpt_clone.py
python test_chatgpt_clone.py
```

## Example

```python
from chatgpt_clone import ChatApp
app = ChatApp()
app.new_chat('c1')
print(''.join(app.ask('c1', 'Hello', lambda p: 'Draft: ' + p)))
```

## How it fits together

ChatApp holds conversations in memory. Pass any function as the model. The included demo writes a draft so the clone runs before you add an API key.

## Limits

This is the chat application. It does not host a model and it does not bill anyone.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
