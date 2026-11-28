class BankError(Exception):
    pass


class InvalidAmountError(BankError):
    def __init__(self, amount):
        self.amount = amount
        super().__init__(f"Некоррекьная сумма: {amount}. Сумма должна быть положительной")


class TooBigAmountError(BankError):
    def __init__(self, amount, balance):
        self.amount = amount
        self.balance = balance
        super().__init__(
            f"Недостаточно средств баланс {balance}, запрошенная сумма {amount}"
        )

class ThisAccountTypeAlreadyExistsError(BankError):
    def __init__(self, account_type):
        self.account_type = account_type
        super().__init__(
            f"Тип аккаунта {account_type} уже существует у клиента"
        )
