class ATM:
    def __init__(self, bank):
        self.bank = bank

    def show_accounts(self, client_name):
        client = self.bank.find_client(client_name)
        return client.accounts

    def withdraw(self, client_name, account_type, amount):

        self.account.withdraw(amount)

    def deposit(self, client_name, account_type, amount):
        self.account.deposit(amount)