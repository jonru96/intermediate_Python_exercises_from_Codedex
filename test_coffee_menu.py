import unittest

from coffee_menu import CoffeeMenu


class TestCoffeeMenu(unittest.TestCase):
    def setUp(self):
        self.coffee = CoffeeMenu()

    def test_get_price_existing_item(self):
        price = self.coffee.get_price('espresso')
        self.assertEqual(price, 2.50)

    def test_get_price_non_existing_item(self):
        with self.assertRaises(KeyError):
            self.coffee.get_price('mocha')
    def test_add_item(self):
        self.coffee.add_item('mocha', 4.00)
        self.assertIn('mocha', self.coffee.menu)

    def tearDown(self):
        self.coffee = None

if __name__ == '__main__':
    unittest.main()