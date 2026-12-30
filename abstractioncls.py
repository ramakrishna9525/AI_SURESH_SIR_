Task 1: Payment Gateway
Abstract Class: Payment with abstract method pay()

Implementations: UPI, CreditCard, NetBanking

Python
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class UPI(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI.")

class CreditCard(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card.")

class NetBanking(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Net Banking.")

# Testing Task 1
payments = [UPI(), CreditCard(), NetBanking()]
for method in payments:
    method.pay(1500)
Task 2: Product Delivery
Abstract Class: Delivery with abstract method deliver()

Implementations: StandardDelivery, ExpressDelivery

Python
from abc import ABC, abstractmethod

class Delivery(ABC):
    @abstractmethod
    def deliver(self, order_id):
        pass

class StandardDelivery(Delivery):
    def deliver(self, order_id):
        print(f"Order [{order_id}] will be delivered in 5–7 business days via Standard Delivery.")

class ExpressDelivery(Delivery):
    def deliver(self, order_id):
        print(f"Order [{order_id}] will be delivered within 24 hours via Express Delivery.")

# Testing Task 2
std = StandardDelivery()
exp = ExpressDelivery()

std.deliver("ORD101")
exp.deliver("ORD102")
Task 3: Discount Management
Abstract Class: Discount with abstract method apply_discount()

Implementations: FestivalDiscount, CouponDiscount

Python
from abc import ABC, abstractmethod

class Discount(ABC):
    @abstractmethod
    def apply_discount(self, price):
        pass

class FestivalDiscount(Discount):
    def apply_discount(self, price):
        discount_amount = price * 0.20  # 20% festival discount
        return price - discount_amount

class CouponDiscount(Discount):
    def apply_discount(self, price):
        flat_discount = 250  # ₹250 flat coupon discount
        return max(0, price - flat_discount)

# Testing Task 3
original_price = 2000
festival = FestivalDiscount()
coupon = CouponDiscount()

print(f"Original Price: ₹{original_price}")
print(f"After Festival Discount (20%): ₹{festival.apply_discount(original_price):.2f}")
print(f"After Coupon Discount (₹250 flat): ₹{coupon.apply_discount(original_price):.2f}")
Task 4: Notification System
Abstract Class: Notification with abstract method send()

Implementations: EmailNotification, SMSNotification

Python
from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

class EmailNotification(Notification):
    def send(self, message):
        print(f"[Email] {message}")

class SMSNotification(Notification):
    def send(self, message):
        print(f"[SMS] {message}")

# Testing Task 4
notifiers = [EmailNotification(), SMSNotification()]
for notifier in notifiers:
    notifier.send("Your package is out for delivery.")
Task 5: Product Pricing
Abstract Class: Product with abstract method calculate_price()

Implementations: Mobile, Laptop, Clothing with different pricing logic

Python
from abc import ABC, abstractmethod

class Product(ABC):
    def __init__(self, name, base_price):
        self.name = name
        self.base_price = base_price

    @abstractmethod
    def calculate_price(self):
        pass

class Mobile(Product):
    def calculate_price(self):
        gst = self.base_price * 0.12  # 12% GST
        return self.base_price + gst

class Laptop(Product):
    def calculate_price(self):
        gst = self.base_price * 0.18  # 18% GST
        warranty_fee = 2000
        return self.base_price + gst + warranty_fee

class Clothing(Product):
    def calculate_price(self):
        gst = self.base_price * 0.05  # 5% GST
        discount = self.base_price * 0.10  # 10% seasonal discount
        return self.base_price + gst - discount

# Testing Task 5
items = [
    Mobile("Smartphone", 20000),
    Laptop("Ultrabook", 50000),
    Clothing("Cotton Shirt", 1500)
]

for item in items:
    print(f"{item.name} -> Base: ₹{item.base_price} | Final Price: ₹{item.calculate_pri