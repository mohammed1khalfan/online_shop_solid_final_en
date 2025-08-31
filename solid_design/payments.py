from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass

class CreditCardPayment(PaymentProcessor):
    def pay(self, amount: float) -> None:
        print(f"Processing credit card payment of ${amount}")

class PayPalPayment(PaymentProcessor):
    def pay(self, amount: float) -> None:
        print(f"Processing PayPal payment of ${amount}")

class CryptoPayment(PaymentProcessor):
    def pay(self, amount: float) -> None:
        print(f"Processing cryptocurrency payment of ${amount}")
