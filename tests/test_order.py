import pytest
from solid_design.order import Order, Item
from solid_design.payments import CreditCardPayment, PayPalPayment, CryptoPayment

def test_order_total():
    order = Order()
    order.add_item(Item("Book", 20))
    order.add_item(Item("Pen", 5))
    assert order.calculate_total() == 25

def test_credit_card_payment(capsys):
    CreditCardPayment().pay(50)
    captured = capsys.readouterr()
    assert "credit card" in captured.out

def test_paypal_payment(capsys):
    PayPalPayment().pay(75)
    captured = capsys.readouterr()
    assert "PayPal" in captured.out

def test_crypto_payment(capsys):
    CryptoPayment().pay(100)
    captured = capsys.readouterr()
    assert "cryptocurrency" in captured.out
