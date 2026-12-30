Task 1: Student Management
Requirement: Create a private student name with getter, setter, and deleter.

Python
class Student:
    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and value.strip():
            self.__name = value.strip()
        else:
            print("Invalid name. Name must be a non-empty string.")

    @name.deleter
    def name(self):
        print(f"Deleting student name: {self.__name}")
        del self.__name

# Testing Task 1
s = Student("Ravi")
print("Student Name:", s.name)   # Getter
s.name = "Ravi Kumar"            # Setter
print("Updated Name:", s.name)
del s.name                       # Deleter
Task 2: Bank Account
Requirement: Create a private balance. Allow balance updates only when the amount is valid (non-negative number).

Python
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance if balance >= 0 else 0

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if isinstance(amount, (int, float)) and amount >= 0:
            self.__balance = amount
            print(f"Balance updated to ₹{self.__balance}")
        else:
            print("Invalid amount. Balance must be a non-negative number.")

# Testing Task 2
acc = BankAccount(5000)
print("Current Balance:", acc.balance)
acc.balance = 7500    # Valid update
acc.balance = -1000   # Invalid update
print("Final Balance:", acc.balance)
Task 3: Employee Management
Requirement: Create an employee salary property. Do not allow negative salary.

Python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = 0
        self.salary = salary  # Calls the setter for validation

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value >= 0:
            self.__salary = value
        else:
            print("Salary cannot be negative!")

# Testing Task 3
emp = Employee("Suresh", 40000)
print(f"{emp.name}'s Salary: ₹{emp.salary}")
emp.salary = 45000    # Valid
print(f"Updated Salary: ₹{emp.salary}")
emp.salary = -5000    # Rejected
print(f"Salary after invalid attempt: ₹{emp.salary}")
Task 4: Product Management
Requirement: Create a private product price. Allow reading, updating, and deleting.

Python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value > 0:
            self.__price = value
            print(f"Price of {self.name} updated to ₹{self.__price}")
        else:
            print("Price must be greater than 0.")

    @price.deleter
    def price(self):
        print(f"Deleting price for {self.name}")
        del self.__price

# Testing Task 4
p = Product("Laptop", 55000)
print(f"{p.name} Price: ₹{p.price}")  # Reading
p.price = 52000                       # Updating
print(f"New Price: ₹{p.price}")
del p.price                           # Deleting
Task 5: Mobile Application
Requirement: Create a private mobile number. Allow updating only when it contains 10 digits.

Python
class MobileApp:
    def __init__(self, mobile_number):
        self.__mobile_number = None
        self.mobile_number = mobile_number  # Calls setter for initial validation

    @property
    def mobile_number(self):
        return self.__mobile_number

    @mobile_number.setter
    def mobile_number(self, number):
        number_str = str(number)
        if number_str.isdigit() and len(number_str) == 10:
            self.__mobile_number = number_str
            print(f"Mobile number updated to: {self.__mobile_number}")
        else:
            print("Invalid mobile number! Must contain exactly 10 digits.")

# Testing Task 5
app = MobileApp("9876543210")
print("Registered Number:", app.mobile_number)
app.mobile_number = "12345"       # Invalid (less than 10 digits)
app.mobile_number = "98765abc10"  # Invalid (contains letters)
app.mobile_number = "9123456789"  # Valid
print("Current Number:", app.mobile_number)