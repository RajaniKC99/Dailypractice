# DAY 14 – FULL PYTHON MASTER PRACTICE (ALL CHAPTERS)

"""
#  SECTION 1: Basics & Conditions
# 1. Take a number from the user and check:

# Is it even or odd?
# Is it positive, negative, or zero?
# Is it divisible by both 3 and 5?

num = int(input("Enter a number:"))

# even or odd
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

    # positive, negative or zero
if num == 0:
    print("Zero")
elif num >= 0:
    print("Positive")
elif num < 0:
    print("Negative")

# divisivble by both 3 and 5
if num % 3 == 0 and num % 5 == 0:
    print("The number is divisible by both")
else:
    ("Not divisible by both 3 and 5")


# 2. Take a year from the user:
# Print whether it is a Leap Year or not
# (Do not use any library — use logic only)

year = int(input("Enter a year:"))

if (year % 4 == 0 and year % 100 != 0) or (year % 100 == 0):
    print(f"{year} is leap year.")
else:
    print(f"{year} is not leap year.")

"""
# SECTION 2: Loops & Logic
# 3. Print this pattern using loops:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5


for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end = " ")
    print()


# 4. Take a number and check if it is a Perfect Number
# (A number where sum of its divisors equals itself — e.g. 28 = 1+2+4+7+14)

num = 28
sum = 0

for i in range(1, num):
    if (num % i == 0):
        sum = sum + i
if (sum == num):
    print("Number is a Perfect Number.")
else:
    print("Number is not a Perfect Number.")


# 5.Print all Armstrong numbers between 1 and 999
# (e.g. 153 = 1³ + 5³ + 3³)
print("Armstrong numbers between 1 and 999:")
for i in range(1, 1000):
   total = 0
   power = len(str(i))
   temp = i
   while temp > 0:
       digit = temp % 10
       total += digit ** power
       temp = temp // 10
   if total == i:
       
      print(i)

# SECTION 3: Functions & Strings
# 6. Write a function count_vowels_consonants(sentence) that returns:
# Total vowels
# Total consonants
# Total spaces
# Total digits
sentence = "Nature is beautiful and provides us with fresh air, water, and peaceful surroundings."

def count_vowels_consonants(sentence):
    vowels = " AEIOUaeiou"
    count_vowels = 0
    count_consonants = 0
    count_spaces = 0
    count_digits = 0

    for ch in sentence:
        if ch in vowels:
            count_vowels += 1
        elif ch.isalpha() and ch not in vowels:
             count_consonants += 1
        elif ch == " ":
            count_spaces += 1
        elif ch.isdigit():
            count_vowels += 1

    return count_vowels, count_consonants, count_spaces, count_digits#

v, c, s, d = count_vowels_consonants(sentence)
print("Total vowels:", v)
print("Total consonants:", c)
print("Total spaces:", s)
print("Total digits:", d)



# 7. Write a function caesar_cipher(text, shift) that:
# Encrypts a message by shifting each letter by the given number
# Decrypts it back by reversing the shift
# (Only shift alphabets, keep spaces and symbols as-is)

def caesar_cipher(text, shift):
    result = ""

    for ch in text:
        if ch.isalpha():
            if ch.isupper():
                base = ord("A")
            else:
                base = ord("a")

            shifted = (ord(ch) - base + shift) % 26
            result += chr(base + shifted)

        else:
            result += ch
    return result

encrypted = caesar_cipher("Hello World!", 3)
print("Encrypted:", encrypted)

decrypted = caesar_cipher(encrypted, -3)
print("Decrypted:", decrypted)



# 8. Take a sentence and:
# Reverse each word individually (not the whole sentence)
# Example: "Hello World" → "olleH dlroW"

sentence = "Humans are intelligent, social beings of the species Homo sapiens, known for their ability to think, communicate, and create complex cultures."

words = sentence.split()

reversed_words = []
for w in words:
    reversed_words.append(w[::-1])

result = " ".join(reversed_words)
print("Original sentence:", sentence)
print("Reversed words:", result)


#  SECTION 4: Lists, Tuples, Dictionaries & Sets
# 9. Write a program to flatten a nested list without using any library:
# Input: [1, [2, 3], [4, [5, 6]], 7]
# Output: [1, 2, 3, 4, 5, 6, 7]

num_list = [1, [2, 3], [4, [5, 6]], 7]

def flatten(lst):
    result = []

    for item in lst:
        if isinstance(item, list):
            inner = flatten(item)
            result += inner
        else:
            result.append(item)

    return result

print("Original list:", num_list)
print("Flattened list:", flatten(num_list))


# 10. Create a dictionary representing a shopping cart:
# Items as keys, price as values
# Add, remove, and update items
# Print total bill with 13% VAT (Nepal VAT rate)

shopping = {
    "Dress" : 39487,
    "Mobile" : 56789,
    "Mosturizer" : 1253,
    "Sunscreen" : 3546,
    "Serum" : 1234
    }

# add, remove and update
shopping["Perfume"] = 5436
del shopping["Mobile"]  # or shopping.pop("Mobile")
shopping["Dress"] = 73658

# print all items and calculate total
print("="* 40)
print("        SHOPPING CART")
print("=" * 40)

total = 0
for item, price in shopping.items():
    print(f"Item: {item:15} Price: Rs.{price:,}")
    total += price

# VAt and final bill outside loop
vat = total * 0.13
final_bill = total + vat

print("-" * 40)
print(f"{"Subtotal" :15} Rs.{total:,.2f}")
print(f"{"VAT (13%)" :15} Rs.{vat:,.2f}")
print("=" * 40)
print(f"{"Final Bill":15} Rs.{final_bill:,.2f}")    
print("=" * 40)

"""
# 11.Given a list of words, group them by their first letter using a dictionary:
# Input: ["apple", "ant", "ball", "banana", "cat"]
# Output: {"a": ["apple", "ant"], "b": ["ball", "banana"], "c": ["cat"]}


Input = ["apple", "ant", "ball", "banana", "cat"]

item = {}

for word in Input:
    letter = word[0]

    if letter in item:
        item[letter].append(word)
    else:
        item[letter] = [word]
print(item)


# SECTION 5: Exception Handling
# 12. Write a calculator program (add, subtract, multiply, divide) that handles:
# ZeroDivisionError — division by zero
# ValueError — user enters text instead of number
# KeyboardInterrupt — user presses Ctrl+C
# Use finally to always print "Calculator closed"

try:
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))
    
    print("Add:", num1 + num2)
    print("Subtract:", num1 - num2)
    print("Multiply:", num1 * num2)
    print("Division:", num1 / num2)

except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

except ValueError:
    print("Error: User enters text instead of number.")

except KeyboardInterrupt:
    print("Error: User presses Ctrl+C")

else:
    print("Calculation successful!")
finally:
    print("Calculator closed.")


#13. Create 3 custom exceptions:
# NegativeAgeError — if age is below 0
# TooOldError — if age is above 150
# InvalidNameError — if name contains digits
# Test all three in one program

# step 1 - define all 3 custom exception first
class NegativeAgeError(Exception):
    pass
class TooOldError(Exception):
    pass
class InvalidNameError(Exception):
    pass

# step2 - test all three
try:
    name = input("Enter your name:")
    # "check if name contains digits"

    for ch in name:
        if ch.isdigit():
            raise InvalidNameError("Name cannot contain digits!")
        
    age = int(input("Enter your age:"))
    # check age range

    if age < 0:
        raise NegativeAgeError("Age cannot be below 0")
    elif age > 150:
        raise TooOldError("Age cannot be above 150.")

except NegativeAgeError as e:
    print(f"NegativeAgeError: {e}")

except TooOldError as e:
    print(f"ToodOldError: {e}")
except InvalidNameError as e:
    print(f"InvalidNameError: {e}")
except ValueError:
    print("ValueError: Please enter a valid number for age!")

else:
    print(f"Valid input! Name: {name}, Age: {age}")
finally:
    print("Program finished.")
"""
"""

# SECTION 6: File Handling
# 14. Build a simple Diary App:
# User types an entry
# It gets saved with today's date to diary.txt
# User can view all past entries by reading the file
# User can search for a keyword and print matching lines

import datetime 

class DiaryApp:
    def write_entry(self):
        entry = input("Entry your diary entry:")
        today = datetime.date.today()
        try:
           with open("diary.txt", "a") as f:
              f.write(f"[{today}]: {entry}\n")
           print("Entry saved successfully!")
        except Exception as e:
           print(f"Error saving entry: {e}")

        
    def view_entries(self):
        try:           
           with open("diary.txt", "r") as f:
               content = f.read()
               if content:
                   print("\n--- All Diary Entries---")
                   print(content)
               else:                 
                   print("No entries found!")
        except FileNotFoundError:
            print("No diary file found!")
        

    def search_entry(self):
        keyword = input("Enter keyword to search:")
        try:

           with open("diary.txt", "r") as f:
               lines = f.readlines()
               matches = []
               for line in lines:
                   if keyword.lower() in line.lower():
                       matches.append(line)
               if matches:
                   print(f"\n--- Entries containing '{keyword}' ---" )
                   for match in matches:
                       print(match)
                       
               else:
                   print(f"No entries found with '{keyword}' ")

        except FileNotFoundError:
            print("No diary file found!")


# menu
diary = DiaryApp()
while True:
    print("1. Write entry")
    print("2. View entries")
    print("3. Search entries")
    print("4. Quit")
    choice = input("Choose:")


    if choice == "1":
        diary.write_entry()
    elif choice == "2":
        diary.view_entries()
    elif choice == "3":
        diary.search_entry()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")


"""
"""
# 15.Read a file data.txt (create it with 10 numbers, one per line) and:
# Print the largest and smallest number
# Print the sum and average
# Write the results to a new file summary.txt
# Step 1 - Create data.txt with 10 numbers
try:
    with open("data.txt", "w") as f:
        print("Enter 10 numbers one by one:")
        numbers = []
        for i in range(1, 11):
            num = int(input(f"Enter number {i}: "))
            numbers.append(num)
            f.write(str(num) + "\n")   # write each number on new line
    print("Numbers saved to data.txt!\n")

except ValueError:
    print("Please enter valid numbers!")


# Step 2 - Read data.txt and calculate
try:
    with open("data.txt", "r") as f:
        lines = f.readlines()
        numbers = [int(line.strip()) for line in lines]

    # Largest and smallest
    largest = numbers[0]
    smallest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num

    # Sum and average
    total = 0
    for num in numbers:
        total += num
    average = total / len(numbers)

    # Print results
    print("Numbers:", numbers)
    print("Largest:", largest)
    print("Smallest:", smallest)
    print("Sum:", total)
    print(f"Average: {average:.2f}")

except FileNotFoundError:
    print("data.txt not found!")


# Step 3 - Write results to summary.txt
try:
    with open("summary.txt", "w") as f:
        f.write(f"Numbers: {numbers}\n")
        f.write(f"Largest: {largest}\n")
        f.write(f"Smallest: {smallest}\n")
        f.write(f"Sum: {total}\n")
        f.write(f"Average: {average:.2f}\n")
    print("\nResults saved to summary.txt!")

except Exception as e:
    print(f"Error writing summary: {e}")


"""

# Extra
# Write a class called Person with:
# - name and age attributes
# - a method greet() that returns "Hi I am {name}"
# - a method is_adult() that returns True if age >= 18
# - create an object and test both methods

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hi I am {self.name}."

    def is_adult(self):
        if self.age >= 18:
            return True
        else:
            return False
        
p = [
    Person("Sanjay", 35),
    Person("Reena", 43),
    Person("Ayush", 16),
    Person("Ajay", 21),
    Person("Nira", 15)

]        
for names in p:
    print(names.greet())
    print("Adult:", names.is_adult())
    print("-"* 17)



# SECTION 7: OOP — ALL Concepts One by One
# 16. Class & Object + __init__ + __str__
# Create a class Person with:
# Attributes: name, age, city
# Method introduce() — prints a greeting sentence
# __str__ — returns a nice summary when printed

class Person:
    def __init__(self, name , age, city):
        self.name = name
        self.age = age
        self.city = city

    def introduce(self):
        print(f"Hello! I am {self.name}, {self.age} years old from {self.city}.")

        
    def __str__(self):
        return (f"Name: {self.name}|"
                f"Age: {self.age}|"
                f"City: {self.city}")
p = [
    Person("Gauri", 25, "Lalitpur"),
    Person("Bishow", 32, "Sikkim"),
    Person("Bishal", 31, "Chitwan"),
    Person("Anna", 43, "Kathmandu"),
    Person("Saira", 35, "Bhaktapur")

]
for names in p:
    names.introduce()
    print(names)
    print("-"* 17)


# 17. Inheritance
# Create a parent class Vehicle with:
# Attributes: brand, speed
# Method move()

class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand 
        self.speed = speed

    def move(self):
        print("Brand:", self.brand)
        print("Speed:", self.speed)
    
class Car(Vehicle):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)   # ✅ inherits brand and speed
        self.doors = doors   # ✅ adds something new

    def move(self):
        super().move()
        print(f"Doors:", {self.doors})   # ✅ calls parent move()
        print(f"Car is driving!")   # ✅ adds extra info


class Bike(Vehicle):
    def __init__(self, brand, speed, type):
        super().__init__(brand, speed)
        self.type = type

    def move(self):
        super().move()
        print(f"Type: {self.type}")
        print(f"Bike is riding!")

class Boat(Vehicle):
    def __init__(self, brand, speed, capacity):
        super().__init__(brand, speed)
        self.capacity = capacity
    
    def move(self):
        super().move()
        print(f"Capacity: {self.capacity} passengers")
        print(f"Boat is sailing!")
v = [
    Car("Bugatti Chiron", "440km/h", 2),
    Bike("Yamaha", "200km/h", "Sports"),
    Boat("Titanic", "42km/h", 2400)
]

for vehicles in v:
    vehicles.move()
    print("*"* 16)    


# 18. Multiple Inheritance
# Create classes Father and Mother each with their own skills() method
# Create a class Child that inherits from both and calls both parent skills
class Father:
    def skills(self):   #father 
        print("Father: Painting, Cooking, Singing")
        

class Mother:
    def skills(self):   #mother
        print("Mother: Dancing, Writing, Acting ")



# Child class inheriting from both Father and Mother

class Child(Father, Mother):
    def skills(self):  
        Father.skills(self)
        Mother.skills(self)
        print("Child: Coding, Sports")


# Create object of Child
c = Child()
c.skills()


# 19. Encapsulation
# Create a class Employee with:
# Private attributes: __name, __salary
# Getter and setter methods for both
# A method show_details() that prints info
# Prevent salary from being set to a negative value 

class Employee:
    def __init__(self, name, salary):
        self.__name = name
        self.__salary = salary
    
    # Getters
    def get_name(self):
        return self.__name 
    def get_salary(self):
        return self.__salary
    
     # Setters
    def set_name(self, name):   # name cannot be empty
            self.__name = name
       

    def set_salary(self, new_salary):   # ✅ prevent negative salary
        if (new_salary) >= 0:
            self.__salary = new_salary
        else:
            print("Error: Salary cannot be negative!")


    
    def show_details(self):
        print(f"Name : {self.__name}")
        print(f"Salary: Rs.{self.__salary:,}")

# test the class
emp = Employee("Rajani", 345656)
emp.show_details()

print("\n--- Testing Setters ---")
emp.set_name("Joshua")
emp.set_salary(3456654)
emp.show_details()

print("\n--- Testing Validation ---")
emp.set_salary(-3456)
emp.set_name("")
         
    
# 20. Polymorphism
# Create a function make_sound(animal) that accepts any animal object
# Create classes Dog, Duck, Snake — each with a sound() method
# Call make_sound() on a list of different animals — each prints its own sound
class Animal:
    def make_sound(self):
        print("Animal makes sound.")

class Dog(Animal):
    def make_sound(self):
        print("Dog barks!")
class Duck(Animal):
    def make_sound(self):
        print("Duck quacks.")
class Snake(Animal):
    def make_sound(self):
        print("Snafke hissssss")

# create objects
animals = [Dog(), Duck(), Snake()]


for animal in animals:
    animal.make_sound()
    print("."* 10)


#21. Class Method & Static Method
# Create a class MathHelper with:
# @staticmethod → add(a, b), multiply(a, b)
# @classmethod → description() that prints what the class does
# A regular method power(self, base, exp)

class MathHelper:

    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
    

    @classmethod
    def description(clss):
        print("MathHelper is a utility class that provides basic math operations.")

    def power(self, base, exp):
        return base ** exp

MathHelper.description()   
print("Add:", MathHelper.add(3, 5)) 
print("Multiply:", MathHelper.multiply(4, 6))

m = MathHelper()
print("Power:", m.power(2, 4))        



# 22. Abstraction
# Create an abstract class Shape using ABC module with:
# Abstract method area()
# Abstract method perimeter()
# Create child classes Circle, Rectangle, Triangle that implement both methods.

from abc import ABC, abstractmethod

# abstract method

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass


    def display(self):                    # ✅ one display method for both
        print(f"Area     : {self.area():.2f}")
        print(f"Perimeter: {self.perimeter():.2f}")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return (22/7) * self.radius **2
    
    def perimeter(self):
        return 2 * (22/7) * self.radius
    
        
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
        
    def area(self):
        return self.length * self.breadth
    
    def perimeter(self):
        return 2 * (self.length + self.breadth)
    


class Triangle(Shape):
    def __init__(self, base, height, a, b, c):
        self.base = base
        self.height = height
        self.a = a
        self.b = b
        self.c = c
        
    def area(self):
        return 0.5 * self.base * self.height
    
    def perimeter(self):
        return self.a + self.b + self.c
    


c = [
    Circle(234),
    Circle(2444),
    Circle(7654)
]

for circles in c:
    circles.display()
print("." * 31)

r= [
    Rectangle(67, 74),
    Rectangle(7, 976),
    Rectangle(653, 93),
    ]

for rec in r:
    rec.display()
print("." * 31) 



t = [
    Triangle(23, 456, 32, 453, 284),
    Triangle(97, 46, 332, 45, 24),
    Triangle(93, 136, 692, 83, 28),
    ]

for tri in t:
    tri.display()
print("." * 31) 

# or another way
# shape_names = ["Circle", "Rectangle", "Triangle"]

# for i, shape in enumerate(shapes):
#     print(f"--- {shape_names[i]} ---")
#     shape.display()
#     print("." * 31)
# ----------------------------------------------------



# SECTION 8: Mega Bonus Challenge 🌟
# 23. Build a Library Management System using ALL concepts:

# Class Book — title, author, isbn, available (encapsulation)
# Class Member — name, member_id, borrowed_books
# Class Library — inherits nothing but uses both classes

# Methods: add_book(), borrow_book(), return_book(), show_all_books()
# Save all books to library.txt using file handling
# Handle exceptions when borrowing a book that doesn't exist or is unavailable
# Display a formatted menu for the user to interact with


import os

class Book:
    def __init__(self, title, author, isbn, available=True):  # ✅ default True
        self.__title = title                                   # ✅ encapsulation
        self.__author = author
        self.__isbn = isbn
        self.__available = available

    # Getters
    def get_title(self): return self.__title
    def get_author(self): return self.__author
    def get_isbn(self): return self.__isbn
    def is_available(self): return self.__available

    # Setters
    def set_available(self, status): self.__available = status


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []


class Library:
    def __init__(self):
        self.books = []
        self.members = []
        self.load_from_file()          # load books when Library starts

    def add_book(self, title, author, isbn):
        book = Book(title, author, isbn)
        self.books.append(book)
        self.save_to_file()
        print(f"Book '{title}' added successfully!")

    def borrow_book(self, isbn, member):
        for book in self.books:
            if book.get_isbn() == isbn:
                if book.is_available():
                    book.set_available(False)
                    member.borrowed_books.append(book.get_title())
                    self.save_to_file()
                    print(f"'{book.get_title()}' borrowed successfully!")
                    return
                else:
                    raise Exception("Book not available!")
        raise Exception("Book not found!")

    def return_book(self, isbn, member):
        for book in self.books:
            if book.get_isbn() == isbn:
                book.set_available(True)           # ✅ correct spelling
                member.borrowed_books.remove(book.get_title())
                self.save_to_file()
                print(f"'{book.get_title()}' returned successfully!")
                return
        raise Exception("Book not found!")

    def show_all_books(self):
        if not self.books:
            print("No books in library!")
            return
        print("\n" + "=" * 55)
        print(f"{'TITLE':<20} {'AUTHOR':<15} {'ISBN':<8} STATUS")
        print("=" * 55)
        for book in self.books:
            status = "Available" if book.is_available() else "Borrowed"
            print(f"{book.get_title():<20} {book.get_author():<15} {book.get_isbn():<8} {status}")
        print("=" * 55)

    def save_to_file(self):
        with open("library.txt", "w") as f:
            for book in self.books:
                f.write(f"{book.get_title()},{book.get_author()},{book.get_isbn()},{book.is_available()}\n")

    def load_from_file(self):
        try:
            with open("library.txt", "r") as f:
                for line in f:
                    parts = line.strip().split(",")
                    if len(parts) == 4:
                        title, author, isbn, available = parts
                        book = Book(title, author, isbn, available == "True")
                        self.books.append(book)
        except FileNotFoundError:
            pass   # no file yet — start fresh


# Create library and member
library = Library()
member = Member("Rajani", "M001")

# Menu loop
while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Add book")
    print("2. Borrow book")
    print("3. Return book")
    print("4. Show all books")
    print("5. Quit")

    choice = input("Choose: ")

    if choice == "1":
        title = input("Title: ")
        author = input("Author: ")
        isbn = input("ISBN: ")
        library.add_book(title, author, isbn)

    elif choice == "2":
        isbn = input("Enter ISBN to borrow: ")
        try:
            library.borrow_book(isbn, member)
        except Exception as e:
            print(f"Error: {e}")

    elif choice == "3":
        isbn = input("Enter ISBN to return: ")
        try:
            library.return_book(isbn, member)
        except Exception as e:
            print(f"Error: {e}")

    elif choice == "4":
        library.show_all_books()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")