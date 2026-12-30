
# ID:SSSDP530
# G RAMAKRISHNA



# Task 1 - Two Threads
# Functions: task1(), task2()

# Details: task1() prints Downloading... 10 times, task2() prints Processing... 10 times, both executed using threads.

# Python
import threading

def task1():
    for _ in range(10):
        print("Downloading...")

def task2():
    for _ in range(10):
        print("Processing...")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()
# Task 2 - Student Registration
# Functions: save_student(), send_email(), send_sms()

# Parameters: student_id, name, course

# Python
import threading

def save_student(student_id, name, course):
    print(f"Saved student [{student_id}]: {name} enrolled in {course}")

def send_email(student_id, name, course):
    print(f"Email sent to {name} (ID: {student_id}) for {course} registration")

def send_sms(student_id, name, course):
    print(f"SMS sent to {name} (ID: {student_id}) confirming {course}")

args = (101, "Ravi", "Python")

t1 = threading.Thread(target=save_student, args=args)
t2 = threading.Thread(target=send_email, args=args)
t3 = threading.Thread(target=send_sms, args=args)

for t in (t1, t2, t3):
    t.start()
for t in (t1, t2, t3):
    t.join()
# Task 3 - E-Commerce Order
# Functions: save_order(), send_order_email(), send_sms(), generate_invoice()

# Parameters: order_id, customer_name, product, price

# Python
import threading

def save_order(order_id, customer_name, product, price):
    print(f"Order [{order_id}] saved for {customer_name}: {product} (₹{price})")

def send_order_email(order_id, customer_name, product, price):
    print(f"Order confirmation email sent to {customer_name} for Order [{order_id}]")

def send_sms(order_id, customer_name, product, price):
    print(f"SMS sent to {customer_name}: Order [{order_id}] placed for {product}")

def generate_invoice(order_id, customer_name, product, price):
    print(f"Invoice generated for Order [{order_id}] | {customer_name} | Total: ₹{price}")

args = (5001, "Ravi", "Laptop", 55000)

threads = [
    threading.Thread(target=save_order, args=args),
    threading.Thread(target=send_order_email, args=args),
    threading.Thread(target=send_sms, args=args),
    threading.Thread(target=generate_invoice, args=args),
]

print("Placing Order...")
for t in threads:
    t.start()
for t in threads:
    t.join()
# Task 4 - Banking Transaction
# Functions: update_balance(), send_email(), send_sms(), save_transaction()

# Parameters: account_number, amount

# Python
import threading

def update_balance(account_number, amount):
    print(f"Balance updated for Account {account_number} (Amount: ₹{amount})")

def send_email(account_number, amount):
    print(f"Email alert sent for Account {account_number}: ₹{amount} transacted")

def send_sms(account_number, amount):
    print(f"SMS alert sent for Account {account_number}: ₹{amount} transacted")

def save_transaction(account_number, amount):
    print(f"Transaction saved to ledger for Account {account_number}: ₹{amount}")

args = ("AC123456789", 5000)

threads = [
    threading.Thread(target=update_balance, args=args),
    threading.Thread(target=send_email, args=args),
    threading.Thread(target=send_sms, args=args),
    threading.Thread(target=save_transaction, args=args),
]

for t in threads:
    t.start()
for t in threads:
    t.join()
# Task 5 - Online Course Enrollment
# Functions: save_student(), enroll_course(), send_email(), send_whatsapp()

# Parameters: student_id, student_name, course_name

# Python
import threading

def save_student(student_id, student_name, course_name):
    print(f"Student [{student_id}] {student_name} saved to database")

def enroll_course(student_id, student_name, course_name):
    print(f"Enrolled {student_name} (ID: {student_id}) in {course_name}")

def send_email(student_id, student_name, course_name):
    print(f"Welcome email sent to {student_name} for {course_name}")

def send_whatsapp(student_id, student_name, course_name):
    print(f"WhatsApp confirmation sent to {student_name} for {course_name}")

args = (201, "Anitha", "Data Engineering")

threads = [
    threading.Thread(target=save_student, args=args),
    threading.Thread(target=enroll_course, args=args),
    threading.Thread(target=send_email, args=args),
    threading.Thread(target=send_whatsapp, args=args),
]

for t in threads:
    t.start()
for t in threads:
    t.join()
# Task 6 - Use join()
# Threads: Download, Process, Upload

# Details: Print All tasks completed only after all three threads finish.

# Python
import threading
import time

def download():
    print("Downloading started...")
    time.sleep(1)
    print("Downloading completed.")

def process():
    print("Processing started...")
    time.sleep(2)
    print("Processing completed.")

def upload():
    print("Uploading started...")
    time.sleep(1.5)
    print("Uploading completed.")

t1 = threading.Thread(target=download, name="Download")
t2 = threading.Thread(target=process, name="Process")
t3 = threading.Thread(target=upload, name="Upload")

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All tasks completed")

# Task 7 - Thread Names
# Threads: DatabaseThread, EmailThread, SmsThread, WhatsappThread, InvoiceThread

# Details: Print threading.current_thread().name inside each function.

# Python


import threading

def show_thread_name():
    print(f"Current thread name: {threading.current_thread().name}")

names = ["DatabaseThread", "EmailThread", "SmsThread", "WhatsappThread", "InvoiceThread"]
threads = [threading.Thread(target=show_thread_name, name=n) for n in names]

for t in threads:
    t.start()
for t in threads:
    t.join()



# Task 8 - is_alive()
# Details: Check thread.is_alive() before starting (Not Started), while running (Running), and after join() (Completed).

# Python

import threading
import time

def worker():
    time.sleep(2)

t = threading.Thread(target=worker)

print("Before starting:", t.is_alive())  # False (Not Started)

t.start()
print("While running:", t.is_alive())    # True (Running)

t.join()
print("After join():", t.is_alive())     # False (Completed)


# Task 9 - API Calls Simulation
# Functions: get_products(), get_customers(), get_orders(), get_payments()

# Details: Simulate API delay with time.sleep(3) and compare sequential vs multithreaded execution.

# Python


import threading
import time

def get_products():
    time.sleep(3)
    print("Products fetched")

def get_customers():
    time.sleep(3)
    print("Customers fetched")

def get_orders():
    time.sleep(3)
    print("Orders fetched")

def get_payments():
    time.sleep(3)
    print("Payments fetched")

# 1. Normal (Sequential) Execution
start = time.time()
get_products()
get_customers()
get_orders()
get_payments()
print(f"Sequential time: {time.time() - start:.2f} seconds\n")

# 2. Multithreaded Execution
start = time.time()
threads = [
    threading.Thread(target=get_products),
    threading.Thread(target=get_customers),
    threading.Thread(target=get_orders),
    threading.Thread(target=get_payments),
]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"Multithreaded time: {time.time() - start:.2f} seconds")


# Task 10 - File Processing
# Functions: read_file1(), read_file2(), read_file3()

# Details: Each uses time.sleep(2). Run sequentially first, then with three threads, and compare execution time.

# Python

import threading
import time

def read_file1():
    time.sleep(2)
    print("File 1 read")

def read_file2():
    time.sleep(2)
    print("File 2 read")

def read_file3():
    time.sleep(2)
    print("File 3 read")

# Sequential
start = time.time()
read_file1()
read_file2()
read_file3()
print(f"Sequential time: {time.time() - start:.2f} seconds\n")

# Multithreaded
start = time.time()
threads = [
    threading.Thread(target=read_file1),
    threading.Thread(target=read_file2),
    threading.Thread(target=read_file3),
]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"Multithreaded time: {time.time() - start:.2f} seconds")

# Task 11 - Customer Notification System
# Functions: send_email(), send_sms(), send_whatsapp(), send_push_notification()

# Details: Use threading.Thread() and join().

# Python

import threading

def send_email():
    print("Email notification sent.")

def send_sms():
    print("SMS notification sent.")

def send_whatsapp():
    print("WhatsApp notification sent.")

def send_push_notification():
    print("Push notification sent.")

print("Order placed successfully! Sending notifications...")

threads = [
    threading.Thread(target=send_email),
    threading.Thread(target=send_sms),
    threading.Thread(target=send_whatsapp),
    threading.Thread(target=send_push_notification),
]

for t in threads:
    t.start()
for t in threads:
    t.join()

print("All notifications delivered.")

# Task 12 - Food Delivery Application
# Functions: place_order(), restaurant_notification(), delivery_partner_notification(), customer_notification()

# Python

import threading

def place_order(order_id):
    print(f"Order [{order_id}] saved in database.")

def restaurant_notification(order_id):
    print(f"Restaurant notified for Order [{order_id}].")

def delivery_partner_notification(order_id):
    print(f"Delivery partner assigned for Order [{order_id}].")

def customer_notification(order_id):
    print(f"Customer notified: Order [{order_id}] is confirmed.")

order_id = "FD1024"
place_order(order_id)

threads = [
    threading.Thread(target=restaurant_notification, args=(order_id,)),
    threading.Thread(target=delivery_partner_notification, args=(order_id,)),
    threading.Thread(target=customer_notification, args=(order_id,)),
]

for t in threads:
    t.start()
for t in threads:
    t.join()

# Task 13 - Product Price Fetching
# Functions: amazon_price() (3s), flipkart_price() (2s), meesho_price() (4s)

# Python

import threading
import time

def amazon_price():
    time.sleep(3)
    print("Amazon price received")

def flipkart_price():
    time.sleep(2)
    print("Flipkart price received")

def meesho_price():
    time.sleep(4)
    print("Meesho price received")

threads = [
    threading.Thread(target=amazon_price),
    threading.Thread(target=flipkart_price),
    threading.Thread(target=meesho_price),
]

for t in threads:
    t.start()
for t in threads:
    t.join()
# Task 14 - Thread Parameter Practice
# Function: process_student(student_id, name, course)

# Details: Five threads using args=(...).

# Python


import threading

def process_student(student_id, name, course):
    print(f"Processing Student -> ID: {student_id}, Name: {name}, Course: {course}")

students = [
    (101, "Ravi", "Python"),
    (102, "Kumar", "Java"),
    (103, "Anil", "Angular"),
    (104, "Suresh", "DevOps"),
    (105, "Mahesh", "AWS"),
]

threads = [
    threading.Thread(target=process_student, args=s) for s in students
]

for t in threads:
    t.start()
for t in threads:
    t.join()
# Task 15 - Complete Real-Time E-Commerce Project + Challenge
# Input: Order ID, Customer Name, Product, Price

# Background Operations (6 Threads): Save order to database, Send email, Send SMS, Send WhatsApp, Generate invoice, Update inventory

# Challenge: Includes import time execution time comparison (Sequential vs Multithreaded).

# Python

import threading
import time

def save_order(order_id, customer_name, product, price):
    time.sleep(1)
    print(f"1. Order [{order_id}] saved to database ({customer_name}, {product}, ₹{price})")

def send_email(order_id, customer_name, product, price):
    time.sleep(1)
    print(f"2. Email sent to {customer_name} for Order [{order_id}]")

def send_sms(order_id, customer_name, product, price):
    time.sleep(1)
    print(f"3. SMS sent to {customer_name} for Order [{order_id}]")

def send_whatsapp(order_id, customer_name, product, price):
    time.sleep(1)
    print(f"4. WhatsApp message sent to {customer_name} for Order [{order_id}]")

def generate_invoice(order_id, customer_name, product, price):
    time.sleep(1)
    print(f"5. Invoice generated for Order [{order_id}] - Total: ₹{price}")

def update_inventory(order_id, customer_name, product, price):
    time.sleep(1)
    print(f"6. Inventory updated for product: {product}")

order_id = "ORD9001"
customer_name = "Ravi"
product = "Wireless Headphones"
price = 2500
args = (order_id, customer_name, product, price)

tasks = [
    save_order,
    send_email,
    send_sms,
    send_whatsapp,
    generate_invoice,
    update_inventory,
]

# --- Challenge Part 1: Sequential Execution ---
print("--- Sequential Execution ---")
start_seq = time.time()
for task in tasks:
    task(*args)
seq_time = time.time() - start_seq
print(f"Sequential Execution Time: {seq_time:.2f} seconds\n")

# --- Task 15 + Challenge Part 2: Multithreaded Execution ---
print("--- Multithreaded Execution ---")
start_mt = time.time()
threads = [threading.Thread(target=task, args=args) for task in tasks]

for t in threads:
    t.start()
for t in threads:
    t.join()

mt_time = time.time() - start_mt
print("\nOrder placed successfully")
print("All background tasks completed")
print(f"Multithreaded Execution Time: {mt_time:.2f} seconds")