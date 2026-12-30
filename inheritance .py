Task 1: Employee Names Iterator (Using Inheritance)
Parent Class: BaseIterator (creates the iterator and fetches the next item).

Child Class: EmployeeIterator (inherits iteration logic and holds the 5 employee names).

Python
class BaseIterator:
    def __init__(self, data):
        self.iterator = iter(data)

    def get_next(self):
        return next(self.iterator)

class EmployeeIterator(BaseIterator):
    def __init__(self):
        employees = ["Ravi", "Suresh", "Anitha", "Kiran", "Priya"]
        super().__init__(employees)

emp = EmployeeIterator()
print(emp.get_next())
print(emp.get_next())
print(emp.get_next())
print(emp.get_next())
print(emp.get_next())
Task 2: Numbers List Using next() (Using Inheritance)
Parent Class: DataIterator (handles iterator creation and length).

Child Class: NumberIterator (inherits from DataIterator and prints all 10 numbers using next()).

Python
class DataIterator:
    def __init__(self, items):
        self.items = items
        self.iterator = iter(items)

class NumberIterator(DataIterator):
    def __init__(self):
        numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
        super().__init__(numbers)

    def display_all(self):
        for _ in range(len(self.items)):
            print(next(self.iterator))

nums = NumberIterator()
nums.display_all()
Task 3: Products List One by One (Using Inheritance)
Parent Class: ItemPrinter (provides a reusable print_one_by_one() method using StopIteration).

Child Class: ProductIterator (inherits the printing loop and supplies the 5 products).

Python
class ItemPrinter:
    def __init__(self, items):
        self.iterator = iter(items)

    def print_one_by_one(self):
        while True:
            try:
                print(next(self.iterator))
            except StopIteration:
                break

class ProductIterator(ItemPrinter):
    def __init__(self):
        products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]
        super().__init__(products)

prod = ProductIterator()
prod.print_one_by_one()
Task 4: Tuple of Cities Iterator (Using Inheritance)
Parent Class: TupleContainer (converts any tuple into an iterator).

Child Class: CityIterator (inherits the iterator and loops through the 5 cities).

Python
class TupleContainer:
    def __init__(self, data_tuple):
        self.iterator = iter(data_tuple)

class CityIterator(TupleContainer):
    def __init__(self):
        cities = ("Hyderabad", "Chennai", "Bangalore", "Mumbai", "Delhi")
        super().__init__(cities)

    def show_cities(self):
        for city in self.iterator:
            print(city)

cities_obj = CityIterator()
cities_obj.show_cities()
Task 5: Student Marks Iterator (Using Inheritance)
Parent Class: BaseMarks (stores the marks list and creates the iterator).

Child Class: StudentMarksIterator (inherits from BaseMarks and prints each mark until completion).

Python
class BaseMarks:
    def __init__(self, marks):
        self.iterator = iter(marks)

class StudentMarksIterator(BaseMarks):
    def __init__(self):
        marks = [85, 92, 78, 90, 88, 95]
        super().__init__(marks)

    def print_marks(self):
        while True:
            try:
                mark = next(self.iterator)
                print(f"Mark: {mark}")
            except StopIteration:
                print("All marks have been printed.")
                break

student_marks = StudentMarksIterator()
student_marks.print_marks()