import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import chatgpt_clone as m
class T(unittest.TestCase):
    def test_stream_saved(self):
        app = m.ChatApp(); app.new_chat("c1")
        chunks = app.ask("c1", "Explain RAG", lambda p: "Retrieval answers from notes. " + p)
        self.assertEqual("".join(chunks), app.conversations["c1"].messages[-1].content)
        self.assertEqual(app.conversations["c1"].title, "Explain RAG")
    def test_rejects(self):
        with self.assertRaises(ValueError):
            m.Conversation().add("nope", "x")
        with self.assertRaises(ValueError):
            m.stream_text("a", 0)
    def test_escape_and_duplicate(self):
        self.assertEqual(m.escape_text("<b>"), "&lt;b&gt;")
        app = m.ChatApp(); app.new_chat("c1")
        with self.assertRaises(ValueError):
            app.new_chat("c1")
