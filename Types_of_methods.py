# Task 1: ATM Machine
# Required: Instance Methods

# Details: Store customer name and 
# account balance, check balance, deposit money,
# withdraw money, and display remaining balance.






class ATM:
    def __init__(self, customer_name, balance):
        self.customer_name = customer_name
        self.balance = balance

    def check_balance(self):
        print(f"Customer: {self.customer_name} | Current Balance: ₹{self.balance}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: ₹{amount} | Remaining Balance: ₹{self.balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: ₹{amount} | Remaining Balance: ₹{self.balance}")
        else:
            print("Insufficient balance or invalid amount.")

# Testing Task 1
atm = ATM("Ravi", 10000)
atm.check_balance()
atm.deposit(2500)
atm.withdraw(4000)
atm.check_balance()



# Task 2: Shopping Cart
# Required: Instance + Static Methods

# Details: Store product name and price, 
# add products to the cart, calculate total price
# , apply a 10% discount (using @staticmethod), and display the final bill.


class ShoppingCart:
    def __init__(self):
        self.items = []  # Stores (product_name, price) tuples

    def add_product(self, product_name, price):
        self.items.append((product_name, price))
        print(f"Added: {product_name} (₹{price})")

    def calculate_total(self):
        return sum(price for _, price in self.items)

    @staticmethod
    def apply_discount(total):
        discount = total * 0.10
        return total - discount

    def display_bill(self):
        print("\n--- Final Bill ---")
        for name, price in self.items:
            print(f"{name}: ₹{price}")
        total = self.calculate_total()
        final_amount = ShoppingCart.apply_discount(total)
        print(f"Total Price: ₹{total}")
        print(f"After 10% Discount: ₹{final_amount:.2f}")

# Testing Task 2
cart = ShoppingCart()
cart.add_product("Headphones", 2000)
cart.add_product("Laptop Bag", 1500)
cart.add_product("Mouse", 500)
cart.display_bill()




# Task 3: Employee Management
# Required: Instance + Class Methods

# Details: Store employee name and salary, create company name
# as a class variable, display employee details, display company name
# and change company name for all employees.

class Employee:
    company_name = "TechSoft India"  # Class variable

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"Employee: {self.name} | Salary: ₹{self.salary} | Company: {self.company_name}")

    @classmethod
    def display_company_name(cls):
        print(f"Company Name: {cls.company_name}")

    @classmethod
    def change_company_name(cls, new_name):
        cls.company_name = new_name
        print(f"Company name updated to: {cls.company_name}")

# Testing Task 3
e1 = Employee("Ravi", 40000)
e2 = Employee("Suresh", 55000)

Employee.display_company_name()
e1.display_details()
e2.display_details()

print("-" * 45)
Employee.change_company_name("InnoTech Solutions")
e1.display_details()
e2.display_details()





# Task 4: Hospital Management
# Required: All 3 Methods (Instance + Class + Static)

# Details: Store patient name and age, display patient details, 
# check senior citizen eligibility (60+), display hospital name,
# and calculate consultation fee with a fixed discount.

class Patient:
    hospital_name = "City Care Hospital"  # Class variable

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Instance method
    def display_details(self):
        status = "Eligible for Senior Citizen Discount" if Patient.is_senior(self.age) else "Regular Patient"
        print(f"Patient: {self.name} | Age: {self.age} | {status}")

    # Class method
    @classmethod
    def display_hospital_name(cls):
        print(f"Hospital: {cls.hospital_name}")

    # Static method
    @staticmethod
    def is_senior(age):
        return age >= 60

    # Static method for fixed discount calculation
    @staticmethod
    def calculate_consultation_fee(fee, discount=100):
        return max(0, fee - discount)

# Testing Task 4
Patient.display_hospital_name()
p1 = Patient("Ramesh", 65)
p2 = Patient("Sneha", 28)

p1.display_details()
print(f"Consultation Fee (₹500 with ₹100 fixed discount): ₹{Patient.calculate_consultation_fee(500)}")

p2.display_details()
print(f"Consultation Fee (₹500): ₹500")



# Task 5: Railway Reservation
# Required: Instance + Class + Static Methods

# Details: Store passenger name and ticket price, book a ticket, 
# cancel a ticket, display passenger details, check passenger age
# eligibility, and maintain the total number of bookings.


class TrainTicket:
    total_bookings = 0  # Class variable

    def __init__(self, passenger_name, age, ticket_price):
        self.passenger_name = passenger_name
        self.age = age
        self.ticket_price = ticket_price
        self.is_booked = False

    # Instance method
    def book_ticket(self):
        if not TrainTicket.check_age_eligibility(self.age):
            print(f"Cannot book for {self.passenger_name}: Age must be 5 or older for an individual ticket.")
            return
        if not self.is_booked:
            self.is_booked = True
            TrainTicket.total_bookings += 1
            print(f"Ticket booked for {self.passenger_name} (₹{self.ticket_price}).")
        else:
            print(f"Ticket is already booked for {self.passenger_name}.")

    # Instance method
    def cancel_ticket(self):
        if self.is_booked:
            self.is_booked = False
            TrainTicket.total_bookings -= 1
            print(f"Ticket cancelled for {self.passenger_name}.")
        else:
            print(f"No active booking found for {self.passenger_name}.")

    # Instance method
    def display_details(self):
        status = "Booked" if self.is_booked else "Not Booked / Cancelled"
        print(f"Passenger: {self.passenger_name} | Age: {self.age} | Price: ₹{self.ticket_price} | Status: {status}")

    # Class method
    @classmethod
    def display_total_bookings(cls):
        print(f"Total Active Bookings: {cls.total_bookings}")

    # Static method
    @staticmethod
    def check_age_eligibility(age):
        return age >= 5

# Testing Task 5
t1 = TrainTicket("Kiran", 26, 850)
t2 = TrainTicket("Anitha", 32, 850)
t3 = TrainTicket("Baby Aarav", 3, 0)

t1.book_ticket()
t2.book_ticket()
t3.book_ticket()

TrainTicket.display_total_bookings()
t1.display_details()
t2.display_details()

print("-" * 45)
t1.cancel_ticket()
t1.display_details()
TrainTicket.display_total_bookings()






