# Task 1 — Two API Calls
# Functions: get_products() (2 seconds), get_orders() (3 seconds)

# Requirement: Use asyncio.sleep(), run both with asyncio.gather(), and print the results.

# Python



import asyncio

async def get_products():
    print("Fetching products...")
    await asyncio.sleep(2)
    return "Products received"

async def get_orders():
    print("Fetching orders...")
    await asyncio.sleep(3)
    return "Orders received"

async def main():
    products, orders = await asyncio.gather(
        get_products(),
        get_orders()
    )
    print(products)
    print(orders)

asyncio.run(main())




# Task 2 — Student Dashboard
# Functions: get_student() (2 seconds), get_courses() (3 seconds), get_attendance() (1 second)

# Requirement: Run all three concurrently and display the final results.

# Python



import asyncio

async def get_student():
    print("Loading student details...")
    await asyncio.sleep(2)
    return "Student: Ravi (B.Tech CSE)"

async def get_courses():
    print("Loading courses...")
    await asyncio.sleep(3)
    return "Courses: Python, FastAPI, DBMS"

async def get_attendance():
    print("Loading attendance...")
    await asyncio.sleep(1)
    return "Attendance: 92%"

async def main():
    student, courses, attendance = await asyncio.gather(
        get_student(),
        get_courses(),
        get_attendance()
    )
    print("\n--- Dashboard Ready ---")
    print(student)
    print(courses)
    print(attendance)

asyncio.run(main())


# Task 3 — E-Commerce Order System
# Functions: check_product() (2 seconds), check_payment() (3 seconds), create_order() (2 seconds)

# Requirement: Use asyncio.gather() and print Product Available, Payment Successful, and Order Created.

# Python


import asyncio

async def check_product():
    await asyncio.sleep(2)
    return "Product Available"

async def check_payment():
    await asyncio.sleep(3)
    return "Payment Successful"

async def create_order():
    await asyncio.sleep(2)
    return "Order Created"

async def main():
    results = await asyncio.gather(
        check_product(),
        check_payment(),
        create_order()
    )
    for result in results:
        print(result)

asyncio.run(main())


# Task 4 — Weather Application
# Functions: get_hyderabad_weather(), get_chennai_weather(), get_bangalore_weather()

# Requirement: Each uses await asyncio.sleep(), executes concurrently with asyncio.gather(), and displays the weather information.

# Python


import asyncio

async def get_hyderabad_weather():
    await asyncio.sleep(2)
    return "Hyderabad: 28°C, Partly Cloudy"

async def get_chennai_weather():
    await asyncio.sleep(3)
    return "Chennai: 32°C, Humid & Sunny"

async def get_bangalore_weather():
    await asyncio.sleep(1)
    return "Bangalore: 22°C, Pleasant Breeze"

async def main():
    print("Fetching weather updates...")
    hyd, chn, blr = await asyncio.gather(
        get_hyderabad_weather(),
        get_chennai_weather(),
        get_bangalore_weather()
    )
    print("\n--- Weather Report ---")
    print(hyd)
    print(chn)
    print(blr)

asyncio.run(main())


# Task 5 — Async Banking System
# Functions: check_balance(), get_transactions(), get_account_details()

# Requirement: Use async def, await asyncio.sleep(), and asyncio.gather(), return data from each function, and display all results together.

# Python


import asyncio

async def check_balance():
    await asyncio.sleep(2)
    return "Balance: ₹45,000.00"

async def get_transactions():
    await asyncio.sleep(3)
    return "Recent Transactions: ['-₹1,200 (UPI)', '+₹15,000 (Salary)', '-₹500 (ATM)']"

async def get_account_details():
    await asyncio.sleep(1)
    return "Account: Ravi Kumar | Savings | IFSC: SBIN0001234"

async def main():
    balance, transactions, account_details = await asyncio.gather(
        check_balance(),
        get_transactions(),
        get_account_details()
    )
    print("\n--- Final Banking Response ---")
    print(account_details)
    print(balance)
    print(transactions)

asyncio.run(main())