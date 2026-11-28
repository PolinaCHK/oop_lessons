import random
import string

from account import BankAccount
from credit_account import CreditAccount
from saving_account import SavingAccount


class Client:
    def __init__(self, name):
        self.name = name
        self._accounts = []

    def add_account(self, account):
        self._accounts.append(account)

    def open_account(self, account_type = "debit", balance = 0, number = None):
        if number is None:
            number = ''.join(random.choices(string.digits, k=10))

        if account_type == "debit":
            account = BankAccount(number, self.name, balance)
        elif account_type == "credit":
            account = CreditAccount(number, self.name, balance)
        else:
            account = SavingAccount(number, self.name, balance)

        self._accounts.append(account)
        return account