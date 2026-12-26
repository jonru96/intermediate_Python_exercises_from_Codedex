import unittest
import math

def get_sqrt(n):
  return math.sqrt(n)
def divide(a, b):
  return a / b

class TestUnexpected(unittest.TestCase):
    def test_square(self):
        square_number = get_sqrt(144)
        self.assertEqual(square_number, 12)
    
    def test_negative_square(self):
        with self.assertRaises(ValueError):
            get_sqrt(-144)

    def test_divide(self):
       divided_number = divide(144, 12)
       self.assertEqual(divided_number, 12)

    def test_divided_zero(self):
       with self.assertRaises(ZeroDivisionError):
          divide(144, 0)
    
    


if __name__ == '__main__':
  unittest.main()
