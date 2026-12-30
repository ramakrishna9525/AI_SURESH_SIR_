# Task 1 – Employee Management System
# Classes: Developer, Tester, Manager

# Requirement: All classes must implement work() differently.

# Python




class Developer:
    def work(self):
        print("Developer writes and debugs application code.")

class Tester:
    def work(self):
        print("Tester writes test cases and verifies software quality.")

class Manager:
    def work(self):
        print("Manager plans sprints and coordinates the team.")

# Using polymorphism through a common method
employees = [Developer(), Tester(), Manager()]

for employee in employees:
    employee.work()




# Task 2 – Vehicle Rental System
# Classes: Car, Bike, Bus

# Requirement: Implement a common calculate_rent() method with different rental calculations.





class Vehicle:
    def calculate_rent(self, days):
        raise NotImplementedError("Child class must implement calculate_rent()")

class Car(Vehicle):
    def calculate_rent(self, days):
        rate_per_day = 1500
        return rate_per_day * days

class Bike(Vehicle):
    def calculate_rent(self, days):
        rate_per_day = 400
        return rate_per_day * days

class Bus(Vehicle):
    def calculate_rent(self, days):
        rate_per_day = 5000
        driver_fee = 800 * days
        return (rate_per_day * days) + driver_fee

# Testing Task 2
vehicles = [
    ("Car", Car()),
    ("Bike", Bike()),
    ("Bus", Bus())
]

days = 3
for name, vehicle in vehicles:
    print(f"{name} rent for {days} days: ₹{vehicle.calculate_rent(days)}")


# Task 3 – E-Commerce Payment System
# Classes: UPI, CreditCard, NetBanking

# Requirement: Implement a common pay() method.

# Python




class Payment:
    def pay(self, amount):
        raise NotImplementedError("Child class must implement pay()")

class UPI(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI.")

class CreditCard(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card.")

class NetBanking(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Net Banking.")

def process_payment(payment_method, amount):
    payment_method.pay(amount)

# Testing Task 3
process_payment(UPI(), 1000)
process_payment(CreditCard(), 2500)
process_payment(NetBanking(), 4000)


# Task 4 – Hospital Management System
# Classes: Doctor, Patient, Nurse

# Requirement: Implement a common display_details() method with different information.

# Python



class Doctor:
    def __init__(self, name, specialization):
        self.name = name
        self.specialization = specialization

    def display_details(self):
        print(f"Doctor: Dr. {self.name} | Specialization: {self.specialization}")

class Patient:
    def __init__(self, name, age, illness):
        self.name = name
        self.age = age
        self.illness = illness

    def display_details(self):
        print(f"Patient: {self.name} | Age: {self.age} | Diagnosis: {self.illness}")

class Nurse:
    def __init__(self, name, shift):
        self.name = name
        self.shift = shift

    def display_details(self):
        print(f"Nurse: {self.name} | Shift: {self.shift}")

# Testing Task 4
hospital_records = [
    Doctor("Sharma", "Cardiology"),
    Patient("Ravi", 28, "Viral Fever"),
    Nurse("Anitha", "Night Shift")
]

for person in hospital_records:
    person.display_details()


# Task 5 – Notification System
# Classes: EmailNotification, SMSNotification, WhatsAppNotification

# Requirement: Implement a common send() method.

# Python



class EmailNotification:
    def send(self, message):
        print(f"[Email] Sending email: {message}")

class SMSNotification:
    def send(self, message):
        print(f"[SMS] Sending text message: {message}")

class WhatsAppNotification:
    def send(self, message):
        print(f"[WhatsApp] Sending WhatsApp message: {message}")

def notify_user(notifier, message):
    notifier.send(message)

# Testing Task 5
message = "Your order has been shipped!"
notifiers = [EmailNotification(), SMSNotification(), WhatsAppNotification()]

for notifier in notifiers:
    notify_user(notifier, message)


