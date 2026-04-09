# Day 9 – Python Master Practice (ALL Chapters)


# SECTION 1: CORE BASICS & LOGIC
# 1.Take 3 numbers and:

# print the smallest

# print the middle

# print the largest
# (Do not use sort() or min()/max())
"""
num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
num3 = int(input("Enter third number:"))


# find smallest
if num1 <= num2 and num1 <= num3:
        smallest = num1
elif num2 <= num1 and num2 <= num3:
        smallest = num2
else: 
        smallest = num3


#  find largest
if num1 >= num2 and num1 >= num3:
        largest = num1
elif num2 >= num1 and num2 >= num3:
        largest = num2
else: 
        largest = num3

# find middle
middle = num1 + num2 + num3 - smallest - largest
print("Smallest number:", smallest)
print("Largest number:", largest)
print("Middle number:", middle)

"""

# 2.Check whether a number is prime using a function.

def prime_num(n): 
        if n <= 1:
                return False
        for i in range(2, n):
                if n % i == 0:
                   return False
        else:
                return True

print(prime_num(3))
print(prime_num(4))
print(prime_num(17))


# SECTION 2: STRINGS & DATA TYPES
# 3.Take a paragraph and:

# count words

# count sentences

# count uppercase letters
                
sentence = "You are stronger than you think.Discipline is choosing between what " \
"you want now and what you want most."

# count words
words = sentence.split()
count_words = len(words)

# count sentences
count_sentences = 0
count_upper = 0
for char in sentence:
       if char in ".!":
              count_sentences += 1
       
# count upper case
count_upper = 0 
for char in sentence:
       if char.isupper():
              count_upper += 1


print("Words:", count_words)
print("Sentence:", count_sentences)
print("Upper case:", count_upper)


# 4.Remove all punctuation marks from a string.

sentence = "Push yourself, because no one else is going to do it for you! Dream big. Start small. Act now."
punctuation_marks = "!.,’:;()-?"

sentences = ("")
for char in sentence:
       if char not in punctuation_marks:
              sentences += char

print(sentences)

# SECTION 3: LISTS, TUPLES, SETS
# 5.From a list of numbers:

# convert to tuple

# remove duplicates using a set

# convert back to list (preserve order)
numbers = [3, 5, 3, 7, 2, 5, 9, 2, 1, 7]

#  convert to tuple
numbers_tuple = tuple(numbers)
print("Tuple:", numbers_tuple)

# remove duplicates using a set
seen = set()
unique_list = []


for num in numbers:
       if num not in seen:
              seen.add(num)
              unique_list.append(num)

# convert back to list
final_list = list(unique_list)
print("List without duplicates (order preserved):", final_list)



# 6.Given two lists, find:

# union

# intersection

# difference

first_list = [ 24, 45, 51, 68, 3, 29, 3, 5, 22]
second_list = [22, 4, 3, 5, 44, 55, 31, 45]


set1 = set(first_list)
set2 = set(second_list)

# union
union = set1 | set2

# intersection
intersection = set1 & set2 
# difference
difference = set1 - set2


print("Union:", union)
print("Intersection:", intersection)
print("Difference:", difference)

         
# SECTION 4: DICTIONARIES

# 7.Create a dictionary of employees:

# name → salary
# Increase everyone’s salary by 15%.

employees = {
       "Abhishek" : 57000,
       "Samarth" : 98754,
       "Bharti" : 45678,
       "Harsh" : 2567899
       
}

for name, salary in employees.items():
        new_salary = salary + (salary * 0.15)
        print(f"{name} : {new_salary}")


# 8.Find the key with the maximum value in a dictionary
# (Don’t use max())
marks = {
       "Physics" : 89,
       "Chemistry" : 99,
       "Mathematics" :100,
       "Nepali" : 67
}

max_value = None
max_key = None

for key, value in marks.items():
       if max_value is None or value > max_value:
              max_value = value
              max_key = key
              max = num
print("Key with maximum value:", max_key)
print("Maximum value:", max_value)



# SECTION 5: FUNCTIONS & MODULES
# 9.Write a function that returns:

# minimum

# maximum

# average
# from a list.




def stats(numbers):
       mini = numbers[0]
       max = numbers[0]
       total = 0
       for num in numbers:
              if num < mini:
                     mini = num
              if num > max:
                     max = num
              total += num  
       average = total / len(numbers)
       return mini, max, average
num_list = [59889, 88888, 90065, 5853567, 100764, 987875, 34567886, 654567, 249763]
mn, mx, avg = stats(num_list)

print("Minimum:", mn)
print("Maximum:", mx)
print("Average:", avg)
       


# 10.Create your own module with:

# one math function

# one string function
# and import it into another file.

# main.py

import mymodule

num = 5
print("Square:", mymodule.square(num))

word = "Python"
print("Reversed:", mymodule.reverse_string(word))

"""
# SECTION 6: Exception Handling

# 11.Write a program that:

# handles division by zero

# handles invalid input
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

except ValueError:
    print("Error: Please enter valid numbers only.")

except Exception as e:
    print("Something went wrong:", e)

else:
    print("Calculation successful ✅")

finally:
    print("Program finished.")

"""
# SECTION 7: File Handling (Very Important)

# 12.Create a file students.txt and:

# write 5 student names

# read and print them

# append 2 more names

# step 1: write 5 student names
f = open("students.txt", "w")
f.write("Samarth\nAmar\nSamar\nKrishna\nRam\n")

# step 2: read and print them 
f = open("students.txt", "r")
print("Students in file:")
print(f.read())

#  step 3: append 2 more names
f = open("students.txt", "a")
f.write("Sita\nGita\n")

# read again to see final result
f = open("students.txt", "r")
print("Updated students List:")
print(f.read())



# 13.Create a file marks.txt:

# write student names + marks

# read file and print only students who passed


# step1: write student names with marks
f = open("marks.txt", "w")
f.write("Samarth 97\n")
f.write("Amar 35\n")
f.write("Samar 77\n")
f.write("Krishna 89\n")
f.write("Ram 78\n")

# step 2: read file and print only students who passed
print("Passed students:\n")

f = open("marks.txt", "r")
for line in f:
       name, mark = line.split()
       mark = int(mark)

       if mark >= 40:
              print(name, ":", mark)




# SECTION 8: OOP – FULL COVERAGE
# A. Class, Object, Constructor

# 14.Create a class Person:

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

# 15.Create class Employee(Person):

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

# 16.Add private attribute __password to Employee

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

# 17.Create method get_role() in both Person and Employee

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

# 18.Create abstract class Shape with:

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

# 19.Create class Engine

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




# MINI PROJECT (REAL PYTHON USE)
# 22. Student Record Management System

# Uses: # file handling # OOP # exceptions # lists, dicts# functions

# Features:

# Add student

# View all students

# Save to file

# Load from file
import os

class Student:
       def __init__(self, student_id, name, age, marks):
              self.student_id = student_id
              self.name = name
              self.age = age
              self.marks = marks

       def to_string(self):
              return f"{self.student_id}, {self.name},{self.age},{self.marks}"
       
       @staticmethod
       def from_string(data_line):
              student_id, name, age, marks = data_line.strip().split(",")
              return Student(student_id, name, int(age), float(marks))
       

class StudentManager:
       def __init__(self, filename="students.txt"):
              self.filename = filename
              self.students = []
              self.load_from_file()

       def add_student(self):
              try:
                     student_id = input("Enter ID:")
                     name = input("Enter name:")
                     age = int(input("Enter age:"))
                     marks = float(input("Enter marks:"))


                     student = Student(student_id, name, age, marks)
                     self.students.append(student)
                     print("Student added successfully!\n")
              except ValueError:
                     print("❌ Invalid input. Age must be integer and marks must be number.\n")

       def view_student(self):
              if not self.students:
                     print("No students found.\n")     
                     return
              print("\n Student Records:") 
              print("-"* 40)   
              for s in self.students:
                     print(f"ID: {s.student_id} | Name: {s.name} | Age: {s.age} | Marks: {s.marks} ")  
                     print("-" * 40)


       def save_to_file(self):
              f = open(self.filename, "w") 
              for s in self.students:
                     f.write(s.to_string() + "\n" ) 
              print("Data saved to file!\n")

       
       def load_from_file(self):
              if not os.path.exists(self.filename):
                     return
              try:
                     f = open(self.filename, "r")
                     for line in f:
                            student = Student.from_string(line)
                            self.students.append(student)

              except Exception:
                     print("Error loading file.\n")


def main():
       manager = StudentManager()

       while True:
              print("\n====== Student Record System ======")
              print("1. Add Student")
              print("2. View All Students")
              print("3. Save to File")
              print("4. Exit")


              choice = input("Enter your choice:")

              if choice == "1":
                            manager.add_student()
              elif choice == "2":
                            manager.view_student()
              elif choice == "3":
                            manager.save_to_file()
              elif choice == "4":
                            print("Exiting.... Goodbye!")
                            break
              else:
                            print("Invalid choice. Try again.")


if __name__ == "__main__":
              main()








# BONUS MASTER CHALLENGE

# 23.Build a Contact Book App:

# Store contacts in file

# Use class Contact

# Add / Search / Delete contacts:

import os

class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def to_string(self):
        return f"{self.name},{self.phone},{self.email}"

    @staticmethod
    def from_string(line):
        name, phone, email = line.strip().split(",")
        return Contact(name, phone, email)


class ContactBook:
    def __init__(self, filename="contacts.txt"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def add_contact(self):
        try:
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")

            self.contacts.append(Contact(name, phone, email))
            print("✅ Contact added successfully!\n")
        except Exception:
            print("❌ Error adding contact.\n")

    def view_contacts(self):
        if not self.contacts:
            print("📭 No contacts found.\n")
            return

        print("\n📒 Contact List")
        print("-" * 40)
        for c in self.contacts:
            print(f"Name: {c.name} | Phone: {c.phone} | Email: {c.email}")
        print("-" * 40)

    def search_contact(self):
        keyword = input("Enter name to search: ").lower()
        found = False
        for c in self.contacts:
            if keyword in c.name.lower():
                print(f"🔎 Found → {c.name} | {c.phone} | {c.email}")
                found = True
        if not found:
            print("❌ No contact found.\n")

    def delete_contact(self):
        name = input("Enter name to delete: ").lower()
        for c in self.contacts:
            if c.name.lower() == name:
                self.contacts.remove(c)
                print("🗑 Contact deleted!\n")
                return
        print("❌ Contact not found.\n")

    def save_contacts(self):
        with open(self.filename, "w") as f:
            for c in self.contacts:
                f.write(c.to_string() + "\n")
        print("💾 Contacts saved!\n")

    def load_contacts(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r") as f:
            for line in f:
                self.contacts.append(Contact.from_string(line))


def main():
    book = ContactBook()

    while True:
        print("\n====== 📱 CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Save & Exit")

        choice = input("Choose option: ")

        if choice == "1":
            book.add_contact()
        elif choice == "2":
            book.view_contacts()
        elif choice == "3":
            book.search_contact()
        elif choice == "4":
            book.delete_contact()
        elif choice == "5":
            book.save_contacts()
            print("👋 Goodbye Rajani!")
            break
        else:
            print("❌ Invalid choice.")


if __name__ == "__main__":
    main()
