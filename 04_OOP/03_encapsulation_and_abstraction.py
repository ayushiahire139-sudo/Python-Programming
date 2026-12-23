"""Encapsulation (private state + @property) and abstraction (ABC)."""

from abc import ABC, abstractmethod


class BankAccount:
    """Encapsulates balance so it can only change via validated methods."""

    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        self.owner = owner
        self._balance = max(0.0, initial_balance)  # Convention: protected attribute

    @property
    def balance(self) -> float:
        """Read-only public view of the balance."""
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount


class PaymentProcessor(ABC):
    """Abstract base class defining a contract for payment gateways."""

    @abstractmethod
    def pay(self, amount: float) -> str:
        """Process a payment and return a confirmation message."""


class UPIPayment(PaymentProcessor):
    def pay(self, amount: float) -> str:
        return f"Paid INR {amount:.2f} via UPI."


class CardPayment(PaymentProcessor):
    def pay(self, amount: float) -> str:
        return f"Paid INR {amount:.2f} via Credit/Debit Card."


if __name__ == "__main__":
    print("=== Encapsulation ===")
    account = BankAccount("Ayushi", 1500.0)
    account.deposit(500.0)
    account.withdraw(250.0)
    print(f"  {account.owner}'s Balance: INR {account.balance:.2f}")

    print("\n=== Abstraction ===")
    for processor in (UPIPayment(), CardPayment()):
        print(" ", processor.pay(499.0))
