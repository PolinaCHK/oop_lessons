from account import BankAccount
from credit_account import CreditAccount
from saving_account import SavingAccount
from exeptions import TooBigAmountError, InvalidAmountError, BankError

def get_account(number):
    return

if __name__ == '__main__':
    account = BankAccount("12345", "Vasya", 100)
    account2 = BankAccount("12345", "Vasya", 100)


    if account.__eq__(account2):  # равносильно account == account2
        print("Это одинаковые аккаунты")
    else:
        print("Это разные аккаунты")