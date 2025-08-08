class BankAccount:
    def __init__(self, holder, initial_balance=0):
        self.__holder = holder
        self.__balance = initial_balance
        self.__history = []

    @property
    def balance(self):
        return self.__balance

    @property
    def holder(self):
        return self.__holder

    def deposit(self, amount):
        if amount <= 0:
            return "O valor do depósito deve ser maior que zero."
        self.__balance += amount
        self.__history.append(f"Depósito: R${amount:.2f} | Saldo: R${self.__balance:.2f}")
        return "Depósito realizado com sucesso."

    def withdraw(self, amount):
        if amount <= 0:
            return "O valor do saque deve ser maior que zero."
        if amount > self.__balance:
            return "Saldo insuficiente para o saque."
        self.__balance -= amount
        self.__history.append(f"Saque: R${amount:.2f} | Saldo: R${self.__balance:.2f}")
        return "Saque realizado com sucesso."

    def transfer(self, amount, destination_account):
        if amount <= 0:
            return "O valor da transferência deve ser maior que zero."
        if amount > self.__balance:
            return "Saldo insuficiente para a transferência."
        if not isinstance(destination_account, BankAccount):
            return "Conta de destino inválida."
        self.__balance -= amount
        destination_account.__balance += amount
        self.__history.append(f"Transferência: R${amount:.2f} para {destination_account.holder} | Saldo: R${self.__balance:.2f}")
        destination_account.__history.append(f"Recebimento: R${amount:.2f} de {self.holder} | Saldo: R${destination_account.__balance:.2f}")
        return "Transferência realizada com sucesso."

    def view_statement(self):
        if not self.__history:
            return "Nenhuma transação registrada."
        return "\n".join(self.__history)


if __name__ == "__main__":
    conta1 = BankAccount("Victor", 1000)
    conta2 = BankAccount("João", 500)

    print(conta1.deposit(200))
    print(conta1.withdraw(150))
    print(conta1.transfer(300, conta2))

    print("\nExtrato da conta Victor:")
    print(conta1.view_statement())

    print("\nExtrato da conta João:")
    print(conta2.view_statement())
