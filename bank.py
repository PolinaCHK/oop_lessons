import random

from account import BankAccount
from client import Client
from credit_account import CreditAccount
from exeptions import ThisAccountTypeAlreadyExistsError
from saving_account import SavingAccount


class Bank:
    def __init__(self, name):
        self.name = name
        self._clients = {}

    @staticmethod
    def generate_account_number():
        return str(random.randint(10_000_000, 99_999_999))

    def find_client(self, client_name):
        return self._clients[client_name]

    def register_client(self, name):
        self._clients[name] = Client(name)
        account = BankAccount(
            number=self.generate_account_number(), owner=self._clients[name]
        )
        self._clients[name].add_account(account)

    def add_new_account_to_client(self, account_type, client_name):
        if account_type == "credit":
            account = CreditAccount(
                number=self.generate_account_number(),
                owner=self.find_client(client_name),
                balance=0
            )
        elif account_type == "saving":
            account = SavingAccount(
                number=self.generate_account_number(),
                owner=self.find_client(client_name),
                balance=0
            )
        else:
            account = BankAccount(number=self.generate_account_number(), owner=self.find_client(client_name), balance=0)
        client = self.find_client(client_name)

        for client_account in client.accounts:
            if isinstance(client_account, type(account)):
                raise ThisAccountTypeAlreadyExistsError

        self.find_client(client_name).add_account(account)

    def _find_account(self, account_number):
        for client in self._clients.values():
            for accounts in client._accounts:
                if accounts.number == account_number:
                    return accounts

    def transfer(self, from_account, to_account, amount):
        account1 = self._find_account(from_account)
        account2 = self._find_account(to_account)

        account1.withdraw(amount)
        account2.deposit(amount)
