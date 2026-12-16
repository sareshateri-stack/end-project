
class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active

        if balance < 0:
            raise ValueError("موجودی نمیتواند منفی باشد")

        self._balance = balance
        self._history = []

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمیتواند منفی باشد")

        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():

    print("===== Bank Account Project =====")

    account = BankAccount("Ali", 5000)

    print("\n--- Account Information ---")
    print(account)
    print(repr(account))

    print("\n--- Deposit and Withdraw ---")

    account.deposit(2000)
    account.withdraw(1000)

    print("Balance:", account.balance)
    print("History:", account.history)

    print("\n--- History Methods ---")

    print("Number of transactions:", len(account))
    print("First transaction:", account[0])

    print("\n--- Balance Validation ---")

    try:
        account.balance = -500
    except ValueError as e:
        print("Error:", e)

    print("\n--- Second Account ---")

    acc2 = BankAccount("Reza", 3000)

    print(acc2)

    print("\n--- Comparison Operators ---")

    print("Accounts are equal:", account == acc2)
    print("First account is greater:", account > acc2)

    print("\n--- Addition Operator ---")

    acc3 = account + acc2

    print(acc3)

    print("\n--- Increment Operator ---")

    account += 1000

    print("New balance:", account.balance)
    print("Updated history:", account.history)

    print("\n--- Close Account ---")

    account.close_account()

    try:
        account.deposit(500)
    except ValueError as e:
        print("Error:", e)

    print("\n--- Type Conversion ---")

    print("Float balance:", float(account))

    print("\n--- Boolean Evaluation ---")

    if account:
        print("Account is active and has balance.")
    else:
        print("Account is inactive or has no balance.")


if __name__ == "__main__":
    main()
