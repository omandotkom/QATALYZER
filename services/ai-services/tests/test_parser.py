import unittest

from src.nlp.parser import CommandParser


class CommandParserTest(unittest.TestCase):
    def setUp(self) -> None:
        self.parser = CommandParser()

    def test_parse_indonesian_commands(self) -> None:
        text = '\n'.join([
            'klik tombol "Login"',
            'isi "Email" dengan "test@example.com"',
            'pastikan "Dashboard" terlihat',
        ])

        result = self.parser.parse(text, language='id')

        self.assertEqual(
            result,
            [
                {"action": "click", "target": "button", "text": "Login"},
                {"action": "fill", "target": "input", "label": "Email", "value": "test@example.com"},
                {"action": "assert", "target": "text", "value": "Dashboard", "condition": "visible"},
            ],
        )

    def test_parse_english_commands(self) -> None:
        text = '\n'.join([
            'click button "Login"',
            'fill "Email" with "test@example.com"',
            'assert "Dashboard" is visible',
        ])

        result = self.parser.parse(text, language='en')

        self.assertEqual(len(result), 3)
        self.assertEqual(result[0]["action"], "click")


if __name__ == '__main__':
    unittest.main()
