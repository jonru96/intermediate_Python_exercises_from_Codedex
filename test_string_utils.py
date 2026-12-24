
import unittest

from string_utils import is_capitalized, reverse_string, capitalize_string

class TestStringUtils(unittest.TestCase):
    def test_reverse_string(self):
        text = reverse_string('Jon')
        self.assertEqual('noJ', text)
    
    def test_capitalize_string(self):
        text_capitalized = capitalize_string('jon')
        self.assertEqual('Jon', text_capitalized)

    def test_is_capitalized(self):
        text_is_capitalized = is_capitalized('Jon')
        self.assertTrue(text_is_capitalized)




    

if __name__ == '__main__':
    unittest.main()