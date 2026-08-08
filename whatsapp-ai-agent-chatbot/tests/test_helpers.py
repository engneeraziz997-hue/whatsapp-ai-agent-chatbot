import unittest
from app.utils.helpers import extract_command_and_prompt, clean_phone_number

class TestHelpers(unittest.TestCase):
    def test_clean_phone_number(self):
        self.assertEqual(clean_phone_number("1234567890@s.whatsapp.net"), "1234567890")
        self.assertEqual(clean_phone_number("966500000000"), "966500000000")
        self.assertEqual(clean_phone_number("admin@g.us"), "admin")

    def test_extract_command_and_prompt_with_prefix(self):
        cmd, prompt = extract_command_and_prompt("!gemini Hello AI", "!")
        self.assertEqual(cmd, "gemini")
        self.assertEqual(prompt, "Hello AI")

        cmd, prompt = extract_command_and_prompt("!chatgpt Explain Quantum Physics", "!")
        self.assertEqual(cmd, "chatgpt")
        self.assertEqual(prompt, "Explain Quantum Physics")

        cmd, prompt = extract_command_and_prompt("!reset", "!")
        self.assertEqual(cmd, "reset")
        self.assertEqual(prompt, "")

    def test_extract_command_without_prefix(self):
        cmd, prompt = extract_command_and_prompt("Just a normal text message", "!")
        self.assertIsNone(cmd)
        self.assertEqual(prompt, "Just a normal text message")

        cmd, prompt = extract_command_and_prompt("", "!")
        self.assertIsNone(cmd)
        self.assertEqual(prompt, "")

if __name__ == "__main__":
    unittest.main()
