class BankAccount:
    def __init__(self, balance, account_id):
        self.balance = balance
        self.log_file = f'account_{account_id}.txt'
        self._log_transaction('Account created with balance: ' + str(balance))
    
    
    def _log_transaction(self, message):
        if self.log_file:
            with open(self.log_file, 'a') as f:
                f.write(f"{message}\n")
        
        
    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        
    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        
    def get_balance(self):
        return self.balance
    
    