# OOP (CLASSES & OBJECTS)
# 1.Create a class Student with:

# name

# age

# marks

# And a method that prints all details.

class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

         # method to print details
    def show_details(self):
        print("Name:", self.name) 
        print("Age:", self.age)
        print("Marks:", self.marks)

# creating object
details = Student("Ishan Pandey", 27, 89)

   # calling method
details.show_details()


# 2.Create an object of the class and call the method.

class Cellphone:
    def __init__(self, name, color, brand):
        self.name = name
        self.color = color
        self.brand = brand
        

    def show_details(self):
        print("Name:", self.name) 
        print("Age:", self.color)
        print("Marks:", self.brand)

details = Cellphone("Iphone", "Orange", "Apple")
details.show_details()

 
# 3.Create a class Student with:

# attributes: name, age

# a method display() that prints student details

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

details = Student("Rajani", 27)
details.display()



# 4.Create an object of the Student class and call the display() method.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

details = Student("Anita", 25)
details.display()


 
# 5.Create a class Car with:

# attributes: brand, model, year

# a constructor (__init__)

# a method car_info() that prints car details

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def car_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)


# creating object
car_details = Car("Toyota", "Corolla", 2020)

# displaying info
car_details.car_info()


# 6.Create two objects of the Car class and display their info.
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def car_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)

# creating two objects
car_details1 = Car("Toyota", "Corolla", 2020)
car_details2 = Car("Mercedes-Benz", "C-Class", 2019)

# displaying info
car_details1.car_info()
car_details2.car_info()



# MINI PROJECT (IMPORTANT)
# 7.Bank Account System

# Create a class BankAccount

# Attributes: name, balance

# Methods:

# deposit(amount)

# withdraw(amount)

# display_balance()

class Bank_account():
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
     
    #  deposit
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")

        # withdraw
    def withdraw(self, amount):
        if amount <= self.balance:
          self.balance -= amount
          print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance.")
          


    def display_balance(self):
        print("Name:", self.name)
        print("Balance:", self.balance)

account = Bank_account("Rajani", 1884948)
account.display_balance()
account.deposit(5000)
account.withdraw(2000)



# 8.Create a class Employee with:

# attributes: name, salary

# method display_info()
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    # apply method 
    def display_info(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
print("\nDetails of employee:")
employee1 = Employee("Chris", 189747)
employee2 = Employee("Evans", 737644)

employee1.display_info()
employee2.display_info()


# 9.Create a child class Manager that:

# inherits Employee

# adds attribute department

# overrides display_info()
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def display_info(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)  # call Employee constructor
        self.department = department

    
    def display_info(self):   # overridden method
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)
print("\nDetails of employee:")

manager1 = Manager("Shiva", 38475747, "Engineering")
manager2 = Manager("Parbati", 38475747, "Technology")


manager1.display_info()
manager2.display_info()



# SECTION 6: OOP + LOGIC
# 10.Create a class Rectangle with:

# attributes: length, width

# method area()

# method perimeter()

class Rectangle:
    def __init__(self, length, breadth):
        self.length= length
        self.breadth = breadth
    #  method area()
    def area(self):
        return self.length * self.breadth
    
    #  method perimeter()
    def perimeter(self):
        return 2 * (self.length + self.breadth)
    
rectange1 = Rectangle(23, 45)
print("\nThe area of rectangle1:")
print("Area:", rectange1.area())
print("Perimeter:", rectange1.perimeter())

rectange2 = Rectangle(65, 35)
print("\nThe perimeter of rectangle2:")
print("Area:", rectange2.area())
print("Perimeter:", rectange2.perimeter())


# 11.Create multiple objects and print their area and perimeter.
class Rectangle:
    def __init__(self, length, breadth):
        self.length= length
        self.breadth = breadth
    #  method area()
    def area(self):
        return self.length * self.breadth
    
    #  method perimeter()
    def perimeter(self):
        return 2 * (self.length + self.breadth)
    
rectange1 = Rectangle(23, 45)
rectange2 = Rectangle(65, 35)
rectange3 = Rectangle(100, 635)

print("\nThe area of rectangle1:")
print("Area:", rectange1.area())
print("Perimeter:", rectange1.perimeter())


print("\nThe perimeter of rectangle2:")
print("Area:", rectange2.area())
print("Perimeter:", rectange2.perimeter())

print("\nThe perimeter of rectangle3:")
print("Area:", rectange3.area())
print("Perimeter:", rectange3.perimeter())


# MINI PROJECT (VERY IMPORTANT)
# 12.Student Result System

# Class Student

# Attributes: name, marks (list)

# Methods:

# total_marks()

# average_marks()

# result() → Pass if avg ≥ 40


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


    # applying total marks
    def total_marks(self):
        return sum(self.marks)
        
        

    # applying average marks
    def average_marks(self):
        return self.total_marks() / len(self.marks)
    
    # applying result methods
    def result(self):
        if self.average_marks() >= 40:
            return "Pass"
        else:
            return "Fail"
            
    
    #   display details
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Total marks:", self.total_marks())
        print("Average marks:", self.average_marks())
        print("Result:", self.result())

#  creating object
student1 = Student("Raj Kumar", [89, 34, 56, 75, 99, 100])
student1.display()


# 13. Create a class Book with:
# attributes: title, author, price
# method display()

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print("Book title:", self.title)
        print("Book author:", self.author)
        print("Book price:", self.price)
books = [
    Book("A thousand splendid suns", "Khalid Hosseini", 300),
    Book("A Boy in a Striped pajamas", "John Boyne", 350),
    Book("Rich Dad Poor Dad", "Robert Kiyosaki", 200)
]

for book in books:
    book.display()
    print("-" * 34)


#  14.Create a class Library that:

# stores multiple Book objects in a list

# has methods:

# add_book()

# show_books()

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    

    def display(self):
        print("Book title:", self.title)
        print("Book author:", self.author)
        print("Book price:", self.price)
    

class Library:
        def __init__(self):
            self.books = []

        def add_book(self, book):
            self.books.append(book)

        def show_books(self):
            for book in self.books:
                book.display()
                print("-" * 34)

# Using the classes               
library = Library()  

book1 = Book("Pride and Prejudice", "Jane Austen", 800)
book2 = Book("The Brothers Karamazov", "Fyodor Dostoevsky ", 720)
book3 = Book("The Stranger", "Albert Camus", 800)

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

library.show_books()


# 15. Mini Project (Very Important)

# Simple ATM System

# Class ATM

# Attributes: name, balance

# Methods:

# deposit()

# withdraw()

# check_balance()

class ATM:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")
    
    def withdraw(self, amount):
        if amount <= self.balance:
           self.balance -= amount
           print(f"Withdraw: {amount}")
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Account holder: {self.name}")
        print(f"Current Balance: {self.balance}")
    

acc1 = ATM("Aman", 164757)
acc1.check_balance()
acc1.deposit(6787)
acc1.withdraw(8768)



# 16.Create a class Person with:

# attributes: name, age

# method display()
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

people = [
    Person("Katrina", 35),
    Person("Anisha", 23),
    Person("Salim", 45)
]

for person in people:
    person.display()
    print("-"* 20)


# 17.Create a class Teacher that:

# inherits from Person

# adds attribute subject

# overrides display()
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Subject:", self.subject)

teachers = [
    Teacher("Akshay", 25, "Physics"),
    Teacher("Yamuna", 24, "Health"),
    Teacher("Shove", 23, "Chemistry")
]

for teacher in teachers:
    teacher.display()
    print("-"* 23)

# MINI PROJECT (ALL CHAPTERS TOGETHER)
# 18. Student Management System

# Create a program that:

# Uses class Student

# Attributes:

# name

# marks (list)
# Methods:

# total_marks()

# average_marks()

# result() → Pass if avg ≥ 40
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def total_marks(self):
        return sum(self.marks) 

    def average_marks(self):
        return sum(self.marks) /len(self.marks) 

    def result(self):
        if self.average_marks() >= 40:
            return "Pass"
        else:
            return "Fail"
    
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Total marks:", self.total_marks())
        print("Average marks:", self.average_marks())
        print("Result:", self.result())

students = [
  Student("Mr Beast", [56, 87, 99, 90, 45]),
  Student("Kevin", [56, 76, 98, 89])
]
for student in students:
    student.display()
    print("*"* 20)


# 19.Create a class Account with:

# attributes: holder_name, balance

# methods:

# deposit(amount)

# withdraw(amount)

# show_balance()
class Account:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdraw: {amount}")
        else:
            print("Insufficient balance")

    def show_balance(self):
        print("Holder name:", self.holder_name)
        print("Balance:", self.balance)

    def check_balance(self):
        return self.balance


acc1 = Account("Pheobe", 1234456)
acc1.deposit(6000)
acc1.withdraw(3000)
acc1.show_balance()
print("-"* 24)

acc2 =  Account("Ross", 34756)
acc2.deposit(10000)
acc2.withdraw(6000)
acc2.show_balance()
print("-"* 24)

acc3 =  Account("Monica", 56345)
acc3.deposit(15000)
acc3.withdraw(12000)
acc3.show_balance()
print("-"* 24)

# 20.Create a class SavingAccount that:

# inherits Account

# adds interest_rate

# method add_interest()
class Account:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance
    
class SavingAccount(Account):
    def __init__(self, holder_name, balance, interest_rate):
        super().__init__(holder_name, balance)
        self.interest_rate = interest_rate
    

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest added: {interest}")



    def display(self):
        print("Holder name:", self.holder_name)
        print("Balance:", self.balance)
        print("Interest rate:", self.interest_rate)

    
acc1 = SavingAccount("Chandler", 23456, 0.10)
acc1.display()
acc1.add_interest()
acc1.display()


# MINI PROJECT (ALL CHAPTERS COMBINED)
# 21. Simple Quiz System

# Class Quiz

# Attributes:

# question

# answer

# Method check_answer(user_answer)


class Quiz:
    def __init__(self, question, answer):
        self.question = question 
        self.answer = answer



    def check_answer(self, user_answer):
        if user_answer.lower() == self.answer.lower():
            print("Correct answer!")
        else:
             print("Wrong answer")
             print("Correct answer is:", self.answer)
            

    def display(self):
        print("Question:", self.question)
        
         
    
quizz1 = Quiz("What planet is known as the Red Planet?", "Mars")

quizz1.display()
user_input = input("Enter your answer:")
quizz1.check_answer(user_input)


# 22.Create a class Student:

# attributes: name, marks (list)

# methods:

# total_marks()

# average_marks()

# result() → Pass if avg ≥ 40

class Student:
    def __init__(self, name , marks):
          self.name = name
          self.marks = marks

    def total_marks(self):
         return sum(self.marks)
    
    def average_marks(self):
         return sum(self.marks) / len(self.marks)
    
    def result(self):
        if self.average_marks() >= 40:
            return "Pass"
        else:
            return "Fail"
    
    def display(self):
         print("Name:", self.name)
         print("Marks:", self.marks)
         print("Total marks:", self.total_marks())
         print("Average marks:", self.average_marks())
         print("Result:", self.result())

students = [
     Student("Rajkumar", [67, 78, 45, 87, 89, 100]),
     Student("Yamuna", [56, 67, 86, 34, 82, 88]),
     Student("Rajan", [34, 33, 39, 37, 37, 24])
]

for student in students:
     student.display()
     print("."*30)


# 23.Create a class Teacher that inherits from Student and adds:

# subject

# method display() that prints all details

class Student:
    def __init__(self, name , marks):
         self.name = name
         self.marks = marks

class Teacher(Student):
    def __init__(self, name, marks, subject):
          super().__init__(name, marks)
          self.subject = subject

    def display(self):
         print("Name:", self.name)
         print("Marks:", self.marks)
         print("Subject:", self.subject)

teachers  = [
     Teacher("Ram", [67, 78, 89], "Physics"),
     Teacher("Simran", [77, 88, 90], "Chemistry"),
     Teacher("Arijit", [82, 91, 85], "Mathematics")

]
for teacher in teachers:
     teacher.display()
     print("*"*30)



# 24.Create a class BankAccount:

# attributes: holder_name, balance

# methods: deposit(), withdraw(), display_balance()
class BankAccount:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
         self.balance += amount
         print(f"Deposited: {amount}")
         
    def withdraw(self, amount):
         if amount <= self.balance:
              self.balance -= amount
              print(f"Withdrawn: {amount}")
         else:
              print("Insufficient balance!")

    def display_balance(self):
         print("Holder name", self.holder_name)
         print("Balance:", self.balance)

acc1 = BankAccount("Kiara", 5678765)
acc1.display_balance()
acc1.deposit(6557)
acc1.withdraw(547)
print("^"*30)

acc2 = BankAccount("Shahid", 23456345)
acc2.display_balance()
acc2.deposit(2557)
acc2.withdraw(547)
print("^"*30)

acc3 = BankAccount("Preeti", 9876987)
acc3.display_balance()
acc3.deposit(9857)
acc3.withdraw(6547)
print("^"*30)


# 25.Create a class SavingsAccount:

# inherits from BankAccount

# adds interest_rate

# method add_interest()

class BankAccount:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance
    
class SavingsAccount(BankAccount):
    def __init__(self, holder_name, balance, interest_rate):
          super().__init__(holder_name, balance)
          self.interest_rate = interest_rate
        
    def add_interest(self):
         interest = self.balance * self.interest_rate
         self.balance += interest
         print(f"Interest added: {interest}")

    def display_balance(self):
         print("Holder name:", self.holder_name)
         print("Balance:", self.balance)
         print("Interest rate:", self.interest_rate)

savingaccount = [
     SavingsAccount("Neha", 456543, 0.10),
     SavingsAccount("Shreeya", 8767887, 0.12)

]
for account in savingaccount:
     account.display_balance()
     account.add_interest()
     print(":"*30)


# A. Class, Object, Constructor

# 26.Create a class Person:

# attributes: name, age

# method: display()
class Person:
       def __init__(self, name, age):
              self.name = name 
              self.age = age

       def display(self):
              print("Name:", self.name)
              print("Age:", self.age)

people = [
       Person("Zain", 34),
       Person("Rain", 22),
       Person("Ji Chang Wook", 30),
       Person("Sara", 23),
       Person("Mira", 24)
]             

for names in people:
       names.display()
       print("-"*17)

# B. Inheritance

# 27.Create class Employee(Person):

# add: salary

# override display()
class Person:
       def __init__(self, name, age):
              self.name = name 
              self.age = age

       def display(self):
              print("Name:", self.name)
              print("Age:", self.age)
class Employee(Person):
       def __init__(self, name, age, salary):
              super().__init__(name, age)
              self.salary = salary

       def display(self):
              print("Name:", self.name)
              print("Age:", self.age)
              print("Salary:", self.salary)

people = [
       Employee("Misha", 35, 45677),
       Employee("Raisha", 32, 87999),
       Employee("Maisha", 27, 453245),
       Employee("Pranisha", 23, 87654),
       Employee("Anisha", 24, 245887)
]             

for names in people:
       names.display()
       print("-"*17)


# C. Encapsulation

# 28.Add private attribute __password to Employee

# create getter and setter methods
class Person:
       def __init__(self, name, age):
              self.name = name 
              self.age = age

class Employee(Person):
       def __init__(self, name, age, password):
              super().__init__(name, age)
              self.__password = password

       def get_password(self):
              return self.__password
       
       def set_password(self, new_password):
              if len(new_password) >= 8:
                 self.__password = new_password
              else:
                     print("Password too short!")

       def display(self):
              print("Name:", self.name)
              print("Age:", self.age)
              print("Password: ******** (hidden)")

people = [
       Employee("Karan", 38, "password@123456"),
       Employee("Shiva", 27, "employee@1123456"),
       Employee("Ram", 20, "karan@123456"),
       Employee("Charan", 48, "november@123456"),
       Employee("Raj", 35, "april@123456")
]

for names in people:
       names.display()
       print("*"*23)



# D. Polymorphism

# 29.Create method get_role() in both Person and Employee

# call it using same reference
class Person:
       def __init__(self, name, age):
              self.name = name 
              self.age = age

       def get_role(self):
              print(f"{self.name} is a person.")
              print(f"{self.name} is {self.age} years old.")

class Employee(Person):
       def __init__(self, name, age):
              super().__init__(name, age)


       def get_role(self):
              print(f"{self.name} is a employee.")
              print(f"{self.name} is an {self.age} years old.")
              

people = [
       Employee("Isha", 35),
       Employee("Manisha", 32),
       Employee("Maisha", 27),
       Employee("Pranisha", 23),
       Employee("Anisha", 24)
]             

for p in people:
       p.get_role()
       print("-"*17)




# E. Abstraction (Using abc module)

# 30.Create abstract class Shape with:

# abstract method area()

# Create classes Circle and Rectangle that implement area()
from abc import ABC, abstractmethod

# Abstract class
class Shape(ABC):

       @abstractmethod
       def area(self):
              pass

class Circle(Shape):
       def __init__(self, radius):
              self.radius = radius


       def area(self):
              return (22/7) * self.radius ** 2
              
       
       def display(self):
              print("The area of circle:")
              print("Area:", self.area())
       
class Rectangle(Shape):
       def __init__(self, length, breadth):
              self.length = length
              self.breadth = breadth
       

       def area(self):
              return self.length * self.breadth
              
       def display(self):
              print("The area of rectangle:")
              print("Area:", self.area())


# area of circle
c1 = Circle(65)
c1.display()

c2 = Circle(44)
c2.display()

# area of rectangle
r1= Rectangle(45, 78)
r1.display()

r2 = Rectangle(34, 87)
r2.display()


# F. Composition

# 31.Create class Engine

# Create class Car that has an Engine

class Engine:
       def __init__(self, power):
              self.power = power
       
       def start(self):
              print("Engine started with power:", self.power)
              

class Car:
       def __init__(self, brand, engine):
              self.brand = brand
              self.engine = engine   # Car HAS an Engine (composition)



       def start_car(self):
              print(f"{self.brand} car is starting....")
              self.engine.start()

# create Engine object
engine1 = Engine("150 HP")

# create car object with Engine inside it
car1 = Car("Toyota", engine1)

car1.start_car()



# A. Encapsulation

# 32.Create class User with:

# private attribute __password

# getter & setter

class User:
    def __init__(self, name, age,  password):
        self.name = name
        self.age = age
        self.__password = password

    def get_password(self):
        return self.__password

    def set_password(self, new_password):
        if len(new_password) >= 8:
            self.__password = new_password
        else:
            print("Password too short!")

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Password: ********")


people = [
    User("Bishwo", 45, "password@123456"),
    User("Binayak", 32, "password@123456"),
    User("Sisan", 35, "password@123456"),
    User("Avantika", 31, "password@123456")
]

for names in people:
    names.display()
    print("."* 23)


# B. Inheritance + Polymorphism

# 33.Create class Admin(User):

# override method get_role()

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def get_role(self):
        print(f"{self.name} is a user.")
        

class Admin(User):
    def __init__(self, name, age):
        super().__init__(name, age)

    def get_role(self):
        super().get_role() #  call User's version first
        print(f"{self.name} is an Admin.")
        print(f"She is {self.age} years old.")

    
people = [
    Admin("Anita", 45),
    Admin("Binita", 32),
    Admin("Sunita", 35),
    Admin("Avantika", 31)
]

for names in people:
    names.get_role()
    print("."* 25)


# C. Abstraction

# 34.Create abstract class Payment with:

# method pay(amount)

# Create classes CashPayment, CardPayment implementing pay()
from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CashPayment(Payment):
    def pay(self, amount):
        print(f"Paid Rs.{amount} in Cash")

class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid Rs. {amount} using Card")


# polymorphism in action
payments = [
    CashPayment(),
    CardPayment()
]

for p in payments:
    p.pay(500)



# D. Composition

# 35.Create class CPU

# 19.Create class Computer that has a CPU

class CPU:
    def __init__(self, electricity):
        self.electricity = electricity

    def start(self):
        print("CPU started with electricity:", self.electricity)


class Computer:
    def __init__(self, brand, cpu):
        self.brand = brand 
        self.cpu = cpu
        
    def start_computer(self):
        print(f"{self.brand} computer is starting.....")
        self.cpu.start()

cpu1 = CPU("120W")

com1 = Computer("Lenovo", cpu1)
com1.start_computer()




# A. Base Class

# 36.Create class Vehicle:

# attributes: brand, speed

# method: show_info()
class Vehicle:
   def __init__(self, brand, speed):
      self.brand = brand
      self.speed = speed


   def show_info(self):
      print("BRAND:", self.brand)
      print("SPEED:", self.speed)


v = [ 
   Vehicle("Bugatti", "490 km/h"), 
   Vehicle("Koenigsegg", "322 km/h"),
   Vehicle("Lamborghini", "350 km/h"),
   Vehicle("Porsche", "330 km/h")
]

for names in v:
   names.show_info()
   print("-"* 23)



# B. INHERITANCE + POLYMORPHISM

# 37.Create class Bike(Vehicle):

# override show_info()

class Vehicle:
   def __init__(self, brand, speed):
      self.brand = brand
      self.speed = speed

   def show_info(self):
      print("Brand Name:", self.brand)
      print("Speed:", self.speed)

class Bike(Vehicle):
   def __init__(self, brand, speed):
      super().__init__(brand, speed)


   def show_info(self):
      print("Brand Name:", self.brand)
      print("Speed:", self.speed)

b = [
   Bike("Kawasaki", "400 km/h"),
   Bike("Suzuki", "299 km/h"),
   Bike("TVS", "160 km/h")
]

for names in b:
   names.show_info()
   print("*"* 20)


# C. ENCAPSULATION

# 38.Add private attribute __engine_no with getter & setter.

class Vehicle:
   def __init__(self, brand, speed, engine_no):
      self.brand = brand
      self.speed = speed
      self.__engine_no = engine_no


   def get_engine(self):
      return self.__engine_no
   
   def set_engine(self, engine_num):
      if len(engine_num) >= 8:
         self.__engine_no = engine_num
      else:
         print("Engine Number too short! ")


   def show_info(self):
      print("Brand name:", self.brand)
      print("Speed:", self.speed)
      print("Engine number: ******")

v = [
   Vehicle("Bugatti", "490 km/h", "JF57E-1234567"), 
   Vehicle("Koenigsegg", "322 km/h", "JF57E-1234567"),
   Vehicle("Lamborghini", "350 km/h", "JF57E-1234567"),
   Vehicle("Porsche", "330 km/h", "JF57E-1234567")
]
for names in v:
   names.show_info()
   print("___"* 10)


#  test getter and setter
print("Testing Getter and Setter")
v[0].set_engine("123")
v[0].set_engine("ENGINE987654321")
print("Update Engine No:", v[0].get_engine())



# D. Abstraction

# 39.Create abstract class Appliance with method power_usage().
from abc import ABC, abstractmethod
class Appliance(ABC):

   @abstractmethod
   def power_usage(self):
      pass

# 18.Create classes Fan and AC that implement it.
class Fan(Appliance):
   def power_usage(self):
      print("Fan uses about 75 watts.")


class Refrigerator(Appliance):
   def power_usage(self):
      print("Refrigerator uses about 150 watts.")



appliances = [Fan(), Refrigerator()]

for a in appliances:
   a.power_usage()


# A. Class, Object, Constructor

# 40.Create class Person:

# attributes: name, age

# method: display()
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

P = [
    Person("Shiva", 32),
    Person("Riya", 24),
    Person("Shona", 45),
    Person("Isha", 31)

]
for people in P:
    people.display()
    print("-"* 21)


# B. Inheritance + Polymorphism

# 41.Create class Employee(Person):

# adds salary

# overrides display()

# method get_role()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary


    # overridig display()
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.salary)
  

    def get_role(self):
        print(f"{self.name} is an employee.")
        print(f"{self.name} is {self.age} years old.")
        print(f"Her salary is {self.salary}.")


E = [
    Employee("Shreeya", 26, 456784),
    Employee("Mina", 34, 565433),
    Employee("Miya", 27, 896784),
    Employee("Yamuna", 56, 6784),
    Employee("Shova", 24, 67857),
    Employee("Lina", 65, 57784)
]

for employee in E:
    employee.display()
    employee.get_role()
    print("-"* 23)


# C. Encapsulation

# 42.Add private attribute __password to Employee

# create getter & setter


class Employee:
    def __init__(self, name, age, password):
        self.name = name
        self.age = age
        self.__password = password


    def get_password(self):
        return self.__password
    

    def set_password(self, new_password):
        if len(new_password) >= 8:
            self.__password = new_password
        else:
            print("The password is too short!")

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Password: ********")


employees = [
             Employee("Aria", 32, "password@123456"),
             Employee("Mina", 53, "password@123456"),
             Employee("Shina", 43, "password@123456"),
             Employee("Lina", 22, "password@123456")
]

for e in employees:
    e.display()
    print("-"* 19)




# D. Abstraction

# 43.Create abstract class Shape with area() method

# implement Rectangle and Circle
from abc import ABC, abstractmethod
import math


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2 


    def display(self):
        print("The area of circle:")
        print("Area:", self.area())


class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length 
        self.breadth = breadth


    def area(self):
        return (self.length * self.breadth)
    

    def display(self):
        print("The area of rectangle:")
        print("Area:", self.area())
    
        
c1 = Circle(345)
c1.display()
print("-"* 19)

c2 = Circle(567)
c2.display()
print("-"* 19)


c3 = Circle(876)
c3.display()
print("-"* 19)

r1 = Rectangle(345, 564)
r1.display()
print("-"* 19)

r2 = Rectangle(33, 56)
r2.display()
print("-"* 19)

r3 = Rectangle(45, 54)
r3.display()
print("-"* 19)



# E. Composition

# 44.Create class Engine

# Create class Car that has Engine


class Engine:
    def __init__(self, power):
        self.power = power

    def start(self):
        print("Engine started with power:", self.power)

class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine


    def star_car(self):
        print(f"{self.brand} car is starting....")
        self.engine.start()
    
# create engine object
engine1 = Engine("145 HP")

# create car object with Engine inside it
car1 = Car("Toyota", engine1)
car1.star_car()



# 45. Create a class BankAccount with:

# Attributes: owner, balance
# Methods:

# deposit(amount) — adds money
# withdraw(amount) — raises InsufficientFundsError if balance is too low
# get_balance() — returns current balance
# __str__ — prints account summary nicely
class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited Rs. {amount}. New balance: Rs.{self.balance}")
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(f"Not enough balance! Current balance: Rs.{self.balance}")
        self.balance -= amount
        print(f"Withdrawn Rs.{amount}. New balance: Rs.{self.balance}")

    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"Account Owner: {self.owner} | Balance: Rs.{self.balance}"
    
# test the class
try:
    account = BankAccount("Rajani", 10000)
    print(account)

    account.deposit(500)
    account.withdraw(200)
    print("Current balance:", account.get_balance())

    account.withdraw(5000)   # triggers InsufficientFundsError

except InsufficientFundsError as e:
    print(f"Error: {e}")


# 46. Create a parent class Animal with a method speak()

# Create child classes Dog, Cat, Cow that override speak()
# Loop through a list of animals and call speak() on each (Polymorphism)

class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def speak(self):
        print("Dog barks")

class Cat(Animal):
    def speak(self):
        print("Cat meows")

class Cow(Animal):
    def speak(self):
        print("Cow moos")


# create objects
animals = [Dog(), Cat(), Cow()]

# Polymorphism: same method call for different objects
for animal in animals:
    animal.speak()
    print("-"* 12)