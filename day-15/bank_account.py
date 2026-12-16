"""Day 15: Bank account class.

A small exercise in classes and objects: a BankAccount that tracks
a balance, accepts deposits and withdrawals, and refuses invalid
operations (non-positive amounts, overdrafts).

Run it:
    python3 day-15/bank_account.py
"""


class BankAccount:
    """A simple bank account with a non-negative balance."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if balance < 0:
            raise ValueError("starting balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        """Add amount to the balance and return the new balance."""
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        """Subtract amount from the balance and return the new balance."""
        if amount <= 0:
            raise ValueError("withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        return self.balance

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self.balance:.2f})"


def main() -> None:
    account = BankAccount("Alice", 100.0)
    account.deposit(50.0)
    account.withdraw(30.0)
    print(account)


if __name__ == "__main__":
    account = BankAccount("Alice", 100.0)
    assert account.balance == 100.0
    assert account.deposit(50.0) == 150.0
    assert account.withdraw(30.0) == 120.0
    assert account.withdraw(120.0) == 0.0

    empty = BankAccount("Bob")
    assert empty.balance == 0.0
    assert empty.deposit(10.0) == 10.0

    for bad_call in (
        lambda: BankAccount("Eve", -1.0),
        lambda: account.deposit(0.0),
        lambda: account.deposit(-5.0),
        lambda: account.withdraw(0.0),
        lambda: empty.withdraw(20.0),
    ):
        try:
            bad_call()
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")

    print("All tests passed.")
    main()
