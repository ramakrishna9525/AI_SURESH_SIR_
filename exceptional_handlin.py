Task 1: ATM
Custom Exception: InsufficientBalanceError

Requirements: balance, deposit(), withdraw(), handle insufficient balance, use try, except, else, and finally.

Python
class InsufficientBalanceError(Exception):
    pass

class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Deposit amount must be greater than zero.")
            self.balance += amount
        except ValueError as e:
            print(f"Deposit Error: {e}")
        else:
            print(f"Deposited ₹{amount} successfully. Current Balance: ₹{self.balance}")
        finally:
            print("Deposit operation completed.\n")

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Withdrawal amount must be greater than zero.")
            if amount > self.balance:
                raise InsufficientBalanceError(
                    f"Insufficient balance! Available: ₹{self.balance}, Requested: ₹{amount}"
                )
            self.balance -= amount
        except InsufficientBalanceError as e:
            print(f"Transaction Failed: {e}")
        except ValueError as e:
            print(f"Invalid Input: {e}")
        else:
            print(f"Withdrew ₹{amount} successfully. Remaining Balance: ₹{self.balance}")
        finally:
            print("Thank you for using the ATM.\n")

# Testing Task 1
atm = ATM(5000)
atm.deposit(2000)
atm.withdraw(3000)
atm.withdraw(10000)  # Triggers InsufficientBalanceError
Task 2: Student Marks
Custom Exception: InvalidMarksError

Requirements: Accept student name and marks, validate marks are between 0 and 100, raise InvalidMarksError for invalid marks, handle using try-except.

Python
class InvalidMarksError(Exception):
    pass

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = self.validate_marks(marks)

    def validate_marks(self, marks):
        if marks < 0 or marks > 100:
            raise InvalidMarksError(f"Invalid marks ({marks}) for {self.name}. Marks must be between 0 and 100.")
        return marks

    def display(self):
        print(f"Student: {self.name} | Marks: {self.marks}/100")

# Testing Task 2
try:
    s1 = Student("Ravi", 88)
    s1.display()
    s2 = Student("Suresh", 120)  # Triggers InvalidMarksError
    s2.display()
except InvalidMarksError as e:
    print(f"Error: {e}")
Task 3: Employee Salary
Custom Exception: InvalidSalaryError

Requirements: Employee name and salary, salary cannot be negative, use raise and handle the exception.

Python
class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        self.name = name
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary (₹{salary}) for {self.name}. Salary cannot be negative.")
        self.salary = salary

    def display(self):
        print(f"Employee: {self.name} | Salary: ₹{self.salary}")

# Testing Task 3
try:
    e1 = Employee("Anitha", 45000)
    e1.display()
    e2 = Employee("Kiran", -15000)  # Triggers InvalidSalaryError
    e2.display()
except InvalidSalaryError as e:
    print(f"Error: {e}")
Task 4: E-Commerce
Custom Exceptions: OutOfStockError, InvalidQuantityError

Requirements: Product class with name, price, stock, purchase(quantity), handle all exceptions, and use try-except-else-finally.

Python
class OutOfStockError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def purchase(self, quantity):
        try:
            if not isinstance(quantity, int) or quantity <= 0:
                raise InvalidQuantityError(f"Invalid quantity ({quantity}). Quantity must be a positive integer.")
            if quantity > self.stock:
                raise OutOfStockError(
                    f"Only {self.stock} unit(s) of '{self.name}' available in stock."
                )
            total_cost = self.price * quantity
            self.stock -= quantity
        except InvalidQuantityError as e:
            print(f"Quantity Error: {e}")
        except OutOfStockError as e:
            print(f"Stock Error: {e}")
        else:
            print(f"Purchased {quantity} x {self.name} for ₹{total_cost}. Remaining stock: {self.stock}")
        finally:
            print("Purchase attempt finished.\n")

# Testing Task 4
p = Product("Wireless Mouse", 600, 5)
p.purchase(2)   # Valid
p.purchase(0)   # Triggers InvalidQuantityError
p.purchase(10)  # Triggers OutOfStockError