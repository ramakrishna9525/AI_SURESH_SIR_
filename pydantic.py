#sssdp_530
#G RAMAKRISHNA




Task 1 — Student Registration
Requirements: name, age (18–60), email required; course default "Python Full Stack"; phone optional; POST /students.

Python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int = Field(ge=18, le=60)
    email: str
    course: str = "Python Full Stack"
    phone: str | None = None

@app.post("/students")
def create_student(student: Student):
    return {"message": "Student registered successfully", "data": student}
Task 2 — Employee Registration
Requirements: name min 3 chars, age min 18, salary > 0, department default "IT"; POST /employees.

Python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Employee(BaseModel):
    name: str = Field(min_length=3)
    email: str
    age: int = Field(ge=18)
    salary: float = Field(gt=0)
    department: str = "IT"

@app.post("/employees")
def create_employee(employee: Employee):
    return {"message": "Employee registered successfully", "data": employee}
Task 3 — Product API
Requirements: name min 2 chars, price > 0, quantity min 1, category required; POST /products.

Python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Product(BaseModel):
    name: str = Field(min_length=2)
    price: float = Field(gt=0)
    quantity: int = Field(ge=1)
    category: str

@app.post("/products")
def create_product(product: Product):
    return {"message": "Product added successfully", "data": product}
Task 4 — User Registration with Custom Validator
Requirements: username min 5 chars, age 18+, password min 8 chars, custom validator for email containing @.

Python
from pydantic import BaseModel, Field, field_validator

class User(BaseModel):
    username: str = Field(min_length=5)
    email: str
    password: str = Field(min_length=8)
    age: int = Field(ge=18)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("Email must contain '@'")
        return value

# Test
user = User(username="ravikumar", email="ravi@gmail.com", password="securepassword", age=22)
print(user)
Task 5 — Address Nested Model
Requirements: Address (city, state, pincode) nested inside Student (name, age, address).

Python
from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pincode: str

class Student(BaseModel):
    name: str
    age: int
    address: Address

# Test
student = Student(
    name="Ravi",
    age=22,
    address={
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500072"
    }
)
print(student)
Task 6 — Course and Topics
Requirements: Course with name, duration, and topics: list[str].

Python
from pydantic import BaseModel

class Course(BaseModel):
    name: str
    duration: int
    topics: list[str]

# Test
course = Course(
    name="Python Full Stack",
    duration=6,
    topics=["Python", "FastAPI", "MySQL", "Angular"]
)
print(course)
Task 7 — Student Marks
Requirements: Student with name and marks: dict[str, int].

Python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    marks: dict[str, int]

# Test
student = Student(
    name="Ravi",
    marks={
        "Python": 90,
        "FastAPI": 85,
        "MySQL": 88
    }
)
print(student)
Task 8 — E-Commerce Order
Requirements: Customer (name, email), Item (product_name, price, quantity), and Order (order_id, customer, items: list[Item]).

Python
from pydantic import BaseModel

class Customer(BaseModel):
    name: str
    email: str

class Item(BaseModel):
    product_name: str
    price: float
    quantity: int

class Order(BaseModel):
    order_id: int
    customer: Customer
    items: list[Item]

# Test
order = Order(
    order_id=1001,
    customer={"name": "Ravi", "email": "ravi@gmail.com"},
    items=[
        {"product_name": "Laptop", "price": 55000, "quantity": 1},
        {"product_name": "Mouse", "price": 500, "quantity": 2}
    ]
)
print(order)
Task 9 — Response Model
Requirements: StudentResponse (id, name, email, course) and GET /students/{student_id} returning extra fields (like password and internal_note) to demonstrate how response_model filters output.

Python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    course: str

@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int):
    # Extra fields below are automatically excluded by response_model
    return {
        "id": student_id,
        "name": "Ravi",
        "email": "ravi@gmail.com",
        "course": "Python Full Stack",
        "password": "secret_hashed_password",
        "internal_note": "Batch 4 student"
    }
Task 10 — Employee Custom Validation
Requirements: Employee (name min 3 chars, age 18+, salary > 10,000) with custom @field_validator for age and salary.

Python
from pydantic import BaseModel, Field, field_validator

class Employee(BaseModel):
    name: str = Field(min_length=3)
    age: int
    salary: float

    @field_validator("age")
    @classmethod
    def validate_age(cls, value: int) -> int:
        if value < 18:
            raise ValueError("Age must be at least 18")
        return value

    @field_validator("salary")
    @classmethod
    def validate_salary(cls, value: float) -> float:
        if value <= 10000:
            raise ValueError("Salary must be greater than 10,000")
        return value

# Test
emp = Employee(name="Ravi", age=24, salary=35000)
print(emp)
Task 11 — Banking API (Advanced)
Requirements: Account (account_holder min 3 chars, account_number, balance >= 0, account_type default "Savings").

Python
from pydantic import BaseModel, Field

class Account(BaseModel):
    account_holder: str = Field(min_length=3)
    account_number: str
    balance: float = Field(ge=0)
    account_type: str = "Savings"

# Test
acc = Account(account_holder="Ravi Kumar", account_number="SBIN00012345", balance=15000.0)
print(acc)
Task 12 — Job Application API (Advanced)
Requirements: Applicant (name, email, age, skills: list[str], experience, nested address: Address) with validation for age, email, and experience.

Python
from pydantic import BaseModel, Field, field_validator

class Address(BaseModel):
    city: str
    state: str
    pincode: str

class Applicant(BaseModel):
    name: str = Field(min_length=3)
    email: str
    age: int = Field(ge=18, le=65)
    skills: list[str] = Field(min_length=1)
    experience: float = Field(ge=0)
    address: Address

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address")
        return value

# Test
applicant = Applicant(
    name="Ravi",
    email="ravi@gmail.com",
    age=22,
    skills=["Python", "FastAPI", "SQL"],
    experience=1.0,
    address={"city": "Hyderabad", "state": "Telangana", "pincode": "500004"}
)
print(applicant)
Task 13 — Online Exam API (Advanced)
Requirements: Question (question, options: list[str], answer) and Exam (exam_name, duration, questions: list[Question]).

Python
from pydantic import BaseModel, Field

class Question(BaseModel):
    question: str
    options: list[str] = Field(min_length=2)
    answer: str

class Exam(BaseModel):
    exam_name: str
    duration: int = Field(gt=0)
    questions: list[Question]

# Test
exam = Exam(
    exam_name="Python OOP Quiz",
    duration=30,
    questions=[
        {
            "question": "Which decorator is used for a class method?",
            "options": ["@staticmethod", "@classmethod", "@property", "@override"],
            "answer": "@classmethod"
        }
    ]
)
print(exam)
Task 14 — RAG API (Advanced)
Requirements: RAGRequest (question min 5 chars, top_k 1–20 default 5, temperature 0–1 default 0.2, documents: list[str] at least 1 doc); POST /rag/query.

Python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class RAGRequest(BaseModel):
    question: str = Field(min_length=5)
    top_k: int = Field(default=5, ge=1, le=20)
    temperature: float = Field(default=0.2, ge=0.0, le=1.0)
    documents: list[str] = Field(min_length=1)

@app.post("/rag/query")
def query_rag(request: RAGRequest):
    return {
        "question": request.question,
        "top_k": request.top_k,
        "temperature": request.temperature,
        "doc_count": len(request.documents),
        "status": "RAG query validated and processed"
    }
    
Task 15 — Complete E-Commerce API (Advanced)
Requirements: Models for Customer, Address, Product, CartItem, Order, Payment demonstrating required/optional fields, default values, Field(), nested models, lists, dicts, custom validators, request validation, and response validation.

Python
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

app = FastAPI()

class Customer(BaseModel):
    name: str = Field(min_length=2)
    email: str
    phone: str | None = None

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("Invalid email address")
        return value

class Address(BaseModel):
    city: str = Field(min_length=2)
    state: str = Field(min_length=2)
    pincode: str = Field(min_length=6, max_length=6)

class Product(BaseModel):
    id: int
    name: str = Field(min_length=2)
    price: float = Field(gt=0)
    specs: dict[str, str] = {}

class CartItem(BaseModel):
    product: Product
    quantity: int = Field(ge=1, le=50)

class Payment(BaseModel):
    amount: float = Field(gt=0)
    payment_method: str = "UPI"
    status: str = "Pending"

class OrderRequest(BaseModel):
    order_id: int
    customer: Customer
    address: Address
    items: list[CartItem] = Field(min_length=1)
    payment: Payment

class OrderResponse(BaseModel):
    order_id: int
    customer_name: str
    total_items: int
    amount: float
    payment_method: str
    status: str

@app.post("/orders", response_model=OrderResponse)
def create_order(order: OrderRequest):
    return {
        "order_id": order.order_id,
        "customer_name": order.customer.name,
        "total_items": sum(item.quantity for item in order.items),
        "amount": order.payment.amount,
        "payment_method": order.payment.payment_method,
        "status": "Order Confirmed"
    }