from account import BankAccount
from saving_account import SavingAccount
from credit_account import CreditAccount

class ATM:
    def __init__(self, bank):
        self.bank = bank

    def show_accounts(self, client_name):
        client = self.bank.find_client(client_name)
        return client.accounts #верент список счетов


    def _find_account(self, client_name, account_type): # находим нужный счет для операции

        account_types = {"debit": BankAccount, "saving": SavingAccount, "credit": CreditAccount}
        
        if client_name not in self.bank._clients:
            raise ValueError("Kлиента c таким именем не существует")

        if account_type not in account_types:
            raise ValueError("Такого типа счета не существует")

        accounts = self.show_accounts(client_name)
        account_class = account_types[account_type]

        for account in accounts:
            if type(account) is account_class:
                return account

        raise ValueError("У клиента нет счёта такого типа")


    def withdraw(self, client_name, account_type, amount):

        if not isinstance(amount, (int, float)):
            raise TypeError("Сумма должна быть числом")

        if not isinstance(client_name, str) or not client_name.isalpha():
            raise ValueError("Имя клиента должно содержать только буквы")

        account = self._find_account(client_name, account_type)
        account.withdraw(amount)


    def deposit(self, client_name, account_type, amount):

        if not isinstance(client_name, str) or not client_name.isalpha():
            raise ValueError("Имя клиента должно содержать только буквы")

        if not isinstance(amount, (int, float)):
            raise TypeError("Сумма должна быть числом")
            
        account = self._find_account(client_name, account_type)
        account.deposit(amount)