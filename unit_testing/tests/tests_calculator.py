import unittest
import src.calculator as calculator

class CalculatorTests(unittest.TestCase):

    def test_sum(self):
        self.assertEqual(calculator.sum(2, 3), 5)
        self.assertEqual(calculator.sum(-1, 1), 0)
        self.assertEqual(calculator.sum(-1, -1), -2)

    def test_substract(self):
        self.assertEqual(calculator.substract(5, 3), 2)
        self.assertEqual(calculator.substract(0, 0), 0)
        self.assertEqual(calculator.substract(-1, -1), 0)
        
    def test_multiply(self):
        self.assertEqual(calculator.multiply(2, 3), 6)
        self.assertEqual(calculator.multiply(-1, 1), -1)
        self.assertEqual(calculator.multiply(-1, -1), 1)
        
        
    def test_divide(self):
        self.assertEqual(calculator.divide(6, 3), 2)
        self.assertEqual(calculator.divide(-6, 2), -3)
        self.assertEqual(calculator.divide(-6, -2), 3)
        with self.assertRaises(ValueError):
            calculator.divide(5, 0)