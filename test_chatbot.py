import unittest

from chatbot import get_response


class TestChatbot(unittest.TestCase):
    def test_valid_inputs(self):
        self.assertIn("Hello", get_response("hello", "Asha"))
        self.assertIn("doing well", get_response("how are you?"))
        self.assertIn("welcome", get_response("thank you"))
        self.assertIn("Goodbye", get_response("bye"))

    def test_letter_cases(self):
        self.assertEqual(get_response("HELLO"), get_response("hello"))
        self.assertEqual(get_response("What Is Python"), get_response("what is python"))

    def test_blank_input(self):
        self.assertEqual(get_response(""), "Please type something.")
        self.assertEqual(get_response("    "), "Please type something.")

    def test_unsupported_question(self):
        self.assertIn("don't understand", get_response("what is the weather"))


if __name__ == "__main__":
    unittest.main()
