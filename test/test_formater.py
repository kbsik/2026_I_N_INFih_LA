import unittest
from hello_world.formater import (
    plain_text,
    plain_text_upper_case,
    plain_text_lower_case,
    format_to_json,
    format_to_xml,
    get_formatted,
    PLAIN,
    PLAIN_UP,
    PLAIN_LO,
    JSON,
    XML,
)


class TestFormater(unittest.TestCase):
    def test_plain_text(self):
        self.assertEqual(plain_text("Hello", "Jakub"), "Jakub Hello")

    def test_plain_uppercase(self):
        r = plain_text_upper_case("wwww", "EEEMSG")
        self.assertEqual(r, "EEEMSG WWWW")

    def test_plain_lowercase(self):
        r = plain_text_lower_case("WWWW", "EEEMSG")
        self.assertEqual(r, "eeemsg wwww")

    def test_format_to_json(self):
        r = format_to_json("Hello World!", "Jakub")
        self.assertEqual(r, '{"imie": "Jakub", "msg": "Hello World!"}')

    def test_format_to_xml(self):
        r = format_to_xml("Hello World!", "Jakub")
        expected = (
            "<greetings><name>Jakub</name>"
            "<msg>Hello World!</msg></greetings>"
        )
        self.assertEqual(r, expected)

    def test_get_formatted(self):
        self.assertEqual(get_formatted("Hi", "Jakub", PLAIN), "Jakub Hi")
        self.assertEqual(get_formatted("Hi", "Jakub", PLAIN_UP), "JAKUB HI")
        self.assertEqual(get_formatted("Hi", "Jakub", PLAIN_LO), "jakub hi")
        self.assertEqual(
            get_formatted("Hi", "Jakub", JSON),
            '{"imie": "Jakub", "msg": "Hi"}'
        )
        self.assertEqual(
            get_formatted("Hi", "Jakub", XML),
            "<greetings><name>Jakub</name><msg>Hi</msg></greetings>"
        )
