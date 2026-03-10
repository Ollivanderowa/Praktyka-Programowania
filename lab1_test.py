import unittest
from lab1_code import add

class TestStringAddition(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(add(""), 0)
    def test_single_number(self):
        self.assertEqual(add("5"), 5)
    def test_two_numbers(self):
        self.assertEqual(add("1,2"), 3)
    def test_multiple_numbers(self):
        self.assertEqual(add("1,2,3,4"), 10)
    def test_value_error(self):
        with self.assertRaises(ValueError) as err:
            add("1,-2,3,-4")
        self.assertEqual(str(err.exception), "negatives not allowed: -2, -4")
    def test_newline_deLimiter(self):
        self.assertEqual(add("1\n2,3"), 6)
    