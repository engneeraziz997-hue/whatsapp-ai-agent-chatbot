import unittest
from app.core.memory import ConversationMemory

class TestMemoryManager(unittest.TestCase):
    def setUp(self):
        self.memory = ConversationMemory(max_messages_per_user=4)
        self.user_jid = "test_user_123@s.whatsapp.net"

    def test_add_and_retrieve_messages(self):
        self.memory.add_user_message(self.user_jid, "Hello")
        self.memory.add_assistant_message(self.user_jid, "Hi there!")

        history = self.memory.get_history(self.user_jid)
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["role"], "user")
        self.assertEqual(history[0]["content"], "Hello")
        self.assertEqual(history[1]["role"], "assistant")
        self.assertEqual(history[1]["content"], "Hi there!")

    def test_formatted_context(self):
        self.memory.add_user_message(self.user_jid, "What is 2+2?")
        self.memory.add_assistant_message(self.user_jid, "4")

        context = self.memory.get_formatted_context(self.user_jid)
        self.assertEqual(context, [
            {"role": "user", "content": "What is 2+2?"},
            {"role": "assistant", "content": "4"}
        ])

    def test_max_messages_trimming(self):
        # max capacity is set to 4 in setUp
        self.memory.add_user_message(self.user_jid, "Msg 1")
        self.memory.add_assistant_message(self.user_jid, "Msg 2")
        self.memory.add_user_message(self.user_jid, "Msg 3")
        self.memory.add_assistant_message(self.user_jid, "Msg 4")
        self.memory.add_user_message(self.user_jid, "Msg 5") # should trim Msg 1

        history = self.memory.get_history(self.user_jid)
        self.assertEqual(len(history), 4)
        self.assertEqual(history[0]["content"], "Msg 2")
        self.assertEqual(history[-1]["content"], "Msg 5")

    def test_clear_memory(self):
        self.memory.add_user_message(self.user_jid, "Hello")
        self.memory.clear(self.user_jid)
        self.assertEqual(len(self.memory.get_history(self.user_jid)), 0)

if __name__ == "__main__":
    unittest.main()
