from order import Item, Order
from payments import CreditCardPayment, PayPalPayment, CryptoPayment

# Create order
order = Order()
order.add_item(Item("Laptop", 1200))
order.add_item(Item("Headphones", 150))

total = order.calculate_total()
print(f"Total: ${total}")

# Choose payment method
payment = CryptoPayment()
payment.pay(total)
