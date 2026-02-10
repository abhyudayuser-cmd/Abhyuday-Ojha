import unittest

from ai_assistant import AIAssistant


class TestAIAssistant(unittest.TestCase):
    def setUp(self):
        self.assistant = AIAssistant()

    def test_greeting(self):
        response = self.assistant.respond("hello")
        self.assertIn("AI assistant", response)

    def test_calculation(self):
        response = self.assistant.respond("calculate 2 + 3 * 4")
        self.assertEqual(response, "Result: 14")

    def test_reject_unsafe_calculation(self):
        response = self.assistant.respond("calculate __import__('os').system('echo no')")
        self.assertIn("Only numbers", response)


if __name__ == "__main__":
    unittest.main()
