Task 1: Student Management System
Class: Student

Constructor: student_id, student_name, course_name, fee

Method: display_details()

Python
class Student:
    def __init__(self, student_id, student_name, course_name, fee):
        self.student_id = student_id
        self.student_name = student_name
        self.course_name = course_name
        self.fee = fee

    def display_details(self):
        print(f"Student ID: {self.student_id} Student Name: {self.student_name} Course: {self.course_name} Fee: {self.fee}")

# Creating 3 student objects
s1 = Student(101, "Ravi", "Python", 25000)
s2 = Student(102, "Suresh", "Data Science", 30000)
s3 = Student(103, "Anitha", "Java", 22000)

s1.display_details()
s2.display_details()
s3.display_details()
Task 2: Bank Account Management
Class: BankAccount

Constructor: account_number, customer_name, balance

Methods: deposit(), withdraw(), check_balance()

Python
class BankAccount:
    def __init__(self, account_number, customer_name, balance):
        self.account_number = account_number
        self.customer_name = customer_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return amount
        print("Invalid deposit amount.")
        return 0

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return amount
        print("Insufficient balance or invalid withdrawal amount.")
        return 0

    def check_balance(self):
        return self.balance

# Creating 2 bank account objects
acc1 = BankAccount("ACC101", "Suresh", 10000)
initial_1 = acc1.check_balance()
dep_1 = acc1.deposit(5000)
wd_1 = acc1.withdraw(2000)
print(f"Account Holder: {acc1.customer_name} Initial Balance: {initial_1} Deposit: {dep_1} Withdrawal: {wd_1} Available Balance: {acc1.check_balance()}")

acc2 = BankAccount("ACC102", "Kiran", 15000)
initial_2 = acc2.check_balance()
dep_2 = acc2.deposit(3000)
wd_2 = acc2.withdraw(4000)
print(f"Account Holder: {acc2.customer_name} Initial Balance: {initial_2} Deposit: {dep_2} Withdrawal: {wd_2} Available Balance: {acc2.check_balance()}")
Task 3: Employee Management System
Class: Employee

Constructor: employee_id, employee_name, designation, salary, department

Methods: display_employee(), calculate_annual_salary()

Python
class Employee:
    def __init__(self, employee_id, employee_name, designation, salary, department):
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.designation = designation
        self.salary = salary
        self.department = department

    def calculate_annual_salary(self):
        return self.salary * 12

    def display_employee(self):
        print(
            f"Employee ID: {self.employee_id} Name: {self.employee_name} "
            f"Designation: {self.designation} Department: {self.department} "
            f"Monthly Salary: {self.salary} Annual Salary: {self.calculate_annual_salary()}"
        )

# Creating 3 employee objects
e1 = Employee(501, "Rahul", "Python Developer", 40000, "IT")
e2 = Employee(502, "Priya", "Data Engineer", 50000, "Data")
e3 = Employee(503, "Vikram", "QA Tester", 35000, "Testing")

e1.display_employee()
e2.display_employee()
e3.display_employee()
Task 4: E-Commerce Product Management
Class: Product

Constructor: product_id, product_name, price, quantity

Methods: display_product(), calculate_total_price(), update_quantity()

Python
class Product:
    def __init__(self, product_id, product_name, price, quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def calculate_total_price(self):
        return self.price * self.quantity

    def update_quantity(self, new_quantity):
        if new_quantity >= 0:
            self.quantity = new_quantity
        else:
            print("Quantity cannot be negative.")

    def display_product(self):
        print(f"Product: {self.product_name} Price: {self.price} Quantity: {self.quantity} Total Price: {self.calculate_total_price()}")

# Creating 3 product objects
p1 = Product(1, "Laptop", 50000, 2)
p2 = Product(2, "Mouse", 500, 10)
p3 = Product(3, "Keyboard", 1200, 5)

# Example of updating quantity
p2.update_quantity(8)

products = [p1, p2, p3]
total_inventory_value = 0

for p in products:
    p.display_product()
    total_inventory_value += p.calculate_total_price()

print(f"Total Inventory Value: {total_inventory_value}")
Task 5: Hospital Patient Management
Class: Patient

Constructor: patient_id, patient_name, age, disease, doctor_name

Methods: display_patient(), calculate_consultation_fee()

Python
class Patient:
    def __init__(self, patient_id, patient_name, age, disease, doctor_name):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.age = age
        self.disease = disease
        self.doctor_name = doctor_name

    def calculate_consultation_fee(self):
        return 300 if self.age >= 60 else 500

    def display_patient(self):
        fee = self.calculate_consultation_fee()
        print(
            f"Patient ID: {self.patient_id} Patient Name: {self.patient_name} "
            f"Age: {self.age} Disease: {self.disease} Doctor: {self.doctor_name} "
            f"Consultation Fee: {fee}"
        )

# Creating 3 patient objects
pat1 = Patient(1001, "Ramesh", 35, "Fever", "Dr. Kumar")
pat2 = Patient(1002, "Lakshmi", 65, "Joint Pain", "Dr. Rao")
pat3 = Patient(1003, "Arjun", 28, "Migraine", "Dr. Sharma")

pat1.display_patient()
pat2.display_patient()
pat3.display_patient()