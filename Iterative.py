Task 1: Employee Names Iterator
Requirement: Create a list of 5 employee names and access them using an iterator.

Python
employees = ["Ravi", "Suresh", "Anitha", "Kiran", "Priya"]
emp_iterator = iter(employees)

print(next(emp_iterator))
print(next(emp_iterator))
print(next(emp_iterator))
print(next(emp_iterator))
print(next(emp_iterator))
Task 2: Numbers List Using next()
Requirement: Create a list of 10 numbers and print each number using next().

Python
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
num_iterator = iter(numbers)

for _ in range(len(numbers)):
    print(next(num_iterator))
Task 3: Products List One by One
Requirement: Create a list of 5 products and display products one by one.

Python
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]
prod_iterator = iter(products)

while True:
    try:
        print(next(prod_iterator))
    except StopIteration:
        break
Task 4: Tuple of Cities Iterator
Requirement: Create a tuple of 5 cities and convert it into an iterator.

Python
cities = ("Hyderabad", "Chennai", "Bangalore", "Mumbai", "Delhi")
city_iterator = iter(cities)

for city in city_iterator:
    print(city)
# Task 5: Student Marks Iterator
# Requirement: Create a student marks iterator and print each mark until all values are completed.

# Python
marks = [85, 92, 78, 90, 88, 95]
marks_iterator = iter(marks)

while True:
    try:
        mark = next(marks_iterator)
        print(f"Mark: {mark}")
    except StopIteration:
        print("All marks have been printed.")
        break