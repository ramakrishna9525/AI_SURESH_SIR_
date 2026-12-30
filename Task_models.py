# Task 1: Student Management System
# Class variable: institute

# Instance variables: name, age, course

# Local variable: status (inside display_details())




class Student:
    institute = "GantaSoft"  # Class variable

    def __init__(self, name, age, course):
        self.name = name      # Instance variable
        self.age = age        # Instance variable
        self.course = course  # Instance variable

    def display_details(self):
        status = "Active"     # Local variable
        print(f"Institute: {Student.institute} | Name: {self.name} | Age: {self.age} | Course: {self.course} | Status: {status}")

# Creating 3 student objects
s1 = Student("Ravi", 21, "Python Full Stack")
s2 = Student("Suresh", 22, "Data Science")
s3 = Student("Anitha", 20, "Java")

s1.display_details()
s2.display_details()
s3.display_details()




# Task 2: Bank Account
# Class variable: bank_name

# Instance variables: account_holder, balance

# Local variables: transaction_fee, new_balance (inside methods)


class BankAccount:
    bank_name = "State Bank of India"  # Class variable

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder  # Instance variable
        self.balance = balance                # Instance variable

    def deposit(self, amount):
        message = f"Deposited ₹{amount}"      # Local variable
        self.balance += amount
        print(f"{self.account_holder}: {message}")

    def withdraw(self, amount):
        if amount <= self.balance:
            remaining = self.balance - amount # Local variable
            self.balance = remaining
            print(f"{self.account_holder}: Withdrew ₹{amount}")
        else:
            print(f"{self.account_holder}: Insufficient balance!")

    def display_balance(self):
        print(f"Bank: {BankAccount.bank_name} | Holder: {self.account_holder} | Balance: ₹{self.balance}")

# Creating 2 accounts and performing transactions
acc1 = BankAccount("Ravi", 5000)
acc2 = BankAccount("Kiran", 10000)

acc1.display_balance()
acc1.deposit(2000)
acc1.withdraw(1500)
acc1.display_balance()

print("-" * 50)

acc2.display_balance()
acc2.withdraw(12000)
acc2.deposit(5000)
acc2.display_balance()






# Task 3: Employee Salary Management
# Class variable: company_name

# Instance variables: name, salary, department

# Local variables: bonus, annual_salary (inside calculate_annual_salary())



class Employee:
    company_name = "TechSoft Solutions"  # Class variable

    def __init__(self, name, salary, department):
        self.name = name            # Instance variable
        self.salary = salary        # Instance variable
        self.department = department  # Instance variable

    def calculate_annual_salary(self):
        bonus = 15000  # Local variable
        annual_salary = (self.salary * 12) + bonus  # Local variable
        print(f"Company: {Employee.company_name} | Name: {self.name} | Dept: {self.department} | Annual Salary (incl. bonus): ₹{annual_salary}")

# Creating 3 employee objects
e1 = Employee("Ravi", 30000, "IT")
e2 = Employee("Suresh", 40000, "HR")
e3 = Employee("Priya", 50000, "Finance")

e1.calculate_annual_salary()
e2.calculate_annual_salary()
e3.calculate_annual_salary()




# Task 4: E-Commerce Product
# Class variable: store_name

# Instance variables: product_name, price, quantity

# Local variable: total_price (inside calculate_total_price())

class Product:
    store_name = "QuickKart"  # Class variable

    def __init__(self, product_name, price, quantity):
        self.product_name = product_name  # Instance variable
        self.price = price                # Instance variable
        self.quantity = quantity          # Instance variable

    def display_product(self):
        print(f"Store: {Product.store_name} | Product: {self.product_name} | Price: ₹{self.price} | Qty: {self.quantity}")

    def calculate_total_price(self):
        total_price = self.price * self.quantity  # Local variable
        print(f"  -> Total Price for {self.product_name}: ₹{total_price}")

# Creating 5 products
products = [
    Product("Laptop", 55000, 1),
    Product("Mouse", 500, 2),
    Product("Keyboard", 1200, 1),
    Product("Monitor", 12000, 2),
    Product("Headphones", 2500, 3)
]

for p in products:
    p.display_product()
    p.calculate_total_price()

# Task 5: Hospital Patient Management
# Class variable: hospital_name

# Instance variables: patient_name, age, disease

# Local variable: ward_info (inside display_patient())


class Patient:
    hospital_name = "Apollo Care Hospital"  # Class variable

    def __init__(self, patient_name, age, disease):
        self.patient_name = patient_name  # Instance variable
        self.age = age                    # Instance variable
        self.disease = disease            # Instance variable

    def display_patient(self):
        ward_info = "General Ward"  # Local variable
        print(f"Hospital: {Patient.hospital_name} | Patient: {self.patient_name} | Age: {self.age} | Disease: {self.disease} | Ward: {ward_info}")

# Creating 3 patient objects
p1 = Patient("Ramesh", 45, "Fever")
p2 = Patient("Lakshmi", 32, "Migraine")
p3 = Patient("Arjun", 60, "Diabetes")

p1.display_patient()
p2.display_patient()
p3.display_patient()



# Task 6: Library Management
# Class variable: library_name

# Instance variables: title, author, price

# Local variables: discount, final_price (inside discount_price())


class Book:
    library_name = "City Central Library"  # Class variable

    def __init__(self, title, author, price):
        self.title = title    # Instance variable
        self.author = author  # Instance variable
        self.price = price    # Instance variable

    def display_book(self):
        print(f"Library: {Book.library_name} | Title: {self.title} | Author: {self.author} | Price: ₹{self.price}")

    def discount_price(self):
        discount = self.price * 0.10        # Local variable (10% discount)
        final_price = self.price - discount # Local variable
        print(f"  -> Discounted Price (10% off): ₹{final_price:.2f}")

# Creating 4 book objects
books = [
    Book("Python Crash Course", "Eric Matthes", 600),
    Book("Clean Code", "Robert C. Martin", 800),
    Book("Atomic Habits", "James Clear", 450),
    Book("Alchemist", "Paulo Coelho", 350)
]

for b in books:
    b.display_book()
    b.discount_price()



# Task 7: Food Delivery Application
# Class variable: delivery_app

# Instance variables: customer_name, food_item, price

# Local variables: delivery_charge, total_bill (inside calculate_bill())

# Python




class FoodOrder:
    delivery_app = "QuickBite"  # Class variable

    def __init__(self, customer_name, food_item, price):
        self.customer_name = customer_name  # Instance variable
        self.food_item = food_item          # Instance variable
        self.price = price                  # Instance variable

    def display_order(self):
        print(f"App: {FoodOrder.delivery_app} | Customer: {self.customer_name} | Item: {self.food_item} | Price: ₹{self.price}")

    def calculate_bill(self):
        delivery_charge = 40  # Local variable
        total_bill = self.price + delivery_charge  # Local variable
        print(f"  -> Total Bill (incl. ₹{delivery_charge} delivery): ₹{total_bill}")

# Creating 3 orders
o1 = FoodOrder("Ravi", "Chicken Biryani", 250)
o2 = FoodOrder("Sneha", "Paneer Pizza", 320)
o3 = FoodOrder("Vikram", "Masala Dosa", 120)

for order in (o1, o2, o3):
    order.display_order()
    order.calculate_bill()




# Task 8: Vehicle Management
# Class variable: showroom_name

# Instance variables: brand, model, price

# Local variable: warranty_note (inside display_vehicle())


class Vehicle:
    showroom_name = "Metro Motors"  # Class variable

    def __init__(self, brand, model, price):
        self.brand = brand  # Instance variable
        self.model = model  # Instance variable
        self.price = price  # Instance variable

    def display_vehicle(self):
        warranty_note = "3 Years Warranty"  # Local variable
        print(f"Showroom: {Vehicle.showroom_name} | Brand: {self.brand} | Model: {self.model} | Price: ₹{self.price} | {warranty_note}")

# Creating 5 vehicle objects
vehicles = [
    Vehicle("Honda", "City", 1200000),
    Vehicle("Hyundai", "Creta", 1100000),
    Vehicle("Maruti Suzuki", "Swift", 650000),
    Vehicle("Tata", "Nexon", 900000),
    Vehicle("Kia", "Seltos", 1300000)
]

for v in vehicles:
    v.display_vehicle()


# Task 9: Course Enrollment System
# Class variable: institute_name

# Instance variables: course_name, duration, fee

# Local variables: discount_rate, final_fee (inside calculate_discount())


class Course:
    institute_name = "GantaSoft"  # Class variable

    def __init__(self, course_name, duration, fee):
        self.course_name = course_name  # Instance variable
        self.duration = duration        # Instance variable
        self.fee = fee                  # Instance variable

    def display_course(self):
        print(f"Institute: {Course.institute_name} | Course: {self.course_name} | Duration: {self.duration} | Fee: ₹{self.fee}")

    def calculate_discount(self):
        discount_rate = 0.15  # Local variable (15% discount)
        final_fee = self.fee - (self.fee * discount_rate)  # Local variable
        print(f"  -> Discounted Fee (15% off): ₹{final_fee:.2f}")

# Creating 3 courses
c1 = Course("Python & FastAPI", "3 Months", 15000)
c2 = Course("Data Engineering", "4 Months", 25000)
c3 = Course("Web Development", "3 Months", 12000)

for course in (c1, c2, c3):
    course.display_course()
    course.calculate_discount()





# Task 10: ATM Machine
# Class variable: bank_name

# Instance variables: customer_name, balance, pin

# Local variables: updated_balance, status (inside methods)




class ATM:
    bank_name = "National Bank ATM"  # Class variable

    def __init__(self, customer_name, balance, pin):
        self.customer_name = customer_name  # Instance variable
        self.balance = balance              # Instance variable
        self.pin = pin                      # Instance variable

    def check_balance(self, entered_pin):
        if entered_pin == self.pin:
            status = "PIN Verified"  # Local variable
            print(f"[{ATM.bank_name}] {self.customer_name} ({status}) - Current Balance: ₹{self.balance}")
        else:
            print(f"[{ATM.bank_name}] {self.customer_name} - Incorrect PIN!")

    def deposit(self, amount, entered_pin):
        if entered_pin == self.pin:
            updated_balance = self.balance + amount  # Local variable
            self.balance = updated_balance
            print(f"{self.customer_name}: Deposited ₹{amount}. New Balance: ₹{self.balance}")
        else:
            print(f"{self.customer_name}: Incorrect PIN! Deposit failed.")

    def withdraw(self, amount, entered_pin):
        if entered_pin == self.pin:
            if amount <= self.balance:
                updated_balance = self.balance - amount  # Local variable
                self.balance = updated_balance
                print(f"{self.customer_name}: Withdrew ₹{amount}. New Balance: ₹{self.balance}")
            else:
                print(f"{self.customer_name}: Insufficient balance!")
        else:
            print(f"{self.customer_name}: Incorrect PIN! Withdrawal failed.")

# Creating 2 customer objects
atm1 = ATM("Ravi", 10000, 1234)
atm2 = ATM("Suresh", 5000, 5678)

atm1.check_balance(1234)
atm1.deposit(2000, 1234)
atm1.withdraw(3000, 1234)

print("-" * 50)

atm2.check_balance(9999)  # Wrong PIN test
atm2.check_balance(5678)
atm2.withdraw(6000, 5678) # Insufficient balance test
atm2.withdraw(1500, 5678)