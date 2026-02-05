import unittest
from src.bank_account import BankAccount


class BankAccountTests(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount(100)

    def test_deposit(self):
        self.account.deposit(50)
        self.assertEqual(self.account.get_balance(), 150)
        with self.assertRaises(ValueError):
            self.account.deposit(-20)

    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.get_balance(), 70)
        with self.assertRaises(ValueError):
            self.account.withdraw(200)

    def test_get_balance(self):
        self.assertEqual(self.account.get_balance(), 100)