import random

from account import BankAccount
from client import Client


class Bank:
    def __init__(self, name):
        self.name = name
        self._clients = {}

    @staticmethod
    def generate_account_number():
        return str(random.randint(10_000_000, 99_999_999))

    def register_client(self, name):
        self._clients[name] = Client(name)
        account = BankAccount(
            number=self.generate_account_number(), owner=self._clients[name]
        )
        self._clients[name].add_account(account)

    def find_account(self, account_number):
        ...

    def transfer(self, from_account, to_account, amount):
        ...


bank = Bank("Bank")
bank.register_client("Вася")
bank.register_client("Иван")
client_1 = bank._client["Вася"]
client_2 = bank._client["Иван"]

client_1._accounts[1].deposit(1000)

bank.transfer(
    client_1._accounts[1].number,
    client_2._accounts[1].number,
    500
)

