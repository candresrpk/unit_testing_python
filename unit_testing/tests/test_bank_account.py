import unittest
from src.bank_account import BankAccount


class BankAccountTests(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount(500, 'test123')

    def test_deposit(self):
        self.account.deposit(50)
        self.assertEqual(self.account.get_balance(), 550)
        with self.assertRaises(ValueError):
            self.account.deposit(-20)

    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.get_balance(), 470)
        with self.assertRaises(ValueError):
            self.account.withdraw(200)

    def test_get_balance(self):
        self.assertEqual(self.account.get_balance(), 500)
        
        
    def test_log_transaction(self):
        self.account._log_transaction("Test transaction")
        with open(self.account.log_file, 'r') as f:
            logs = f.read()
        self.assertIn("Test transaction", logs)