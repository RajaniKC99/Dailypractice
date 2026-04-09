# DAY 12 – FULL PYTHON PRACTICE (ALL CHAPTERS)

# SECTION 1: LOGIC & LOOPS

# 1.Print all numbers 1–100 that are divisible by 3 or 5, but not both.
for i in range(1, 101):
    if (i % 3 == 0 or i % 5 == 0) and not (i % 3 == 0 and i % 5 == 0):
        print(i)

    

# 2.Take a number and print sum of digits until it becomes a single-digit number.
# (Use loop)
"""
number = int(input("Enter a number:"))

while number > 10:   # Repeat until single digit
    sum_digit = 0


    while number > 0:
         digit = number % 10
         sum_digit += digit
         number = number // 10

    number = sum_digit # Replace number with sum


print("Final single digit:", number)
"""

# SECTION 2: STRINGS & DATA TYPES

# 3.Take a sentence and:

# count words

# count characters excluding spaces

# count number of vowels & consonants

sentence = "As her younger sister preened and primped, Roya looked at her own reflection in the mirror."

# count words
words = sentence.split()
count_words = len(words)

# count characters excluding spaces
count_char = 0

for char in sentence:
    if char != " ": # exclude spaces
        count_char += 1


# count number of vowels & consonants
count_vowel = 0
count_consonant = 0

vowel = "AEIOUaeiou"


for char in sentence:
    if char.isalpha():  # count only letters
       if char in vowel:
          count_vowel += 1
       else:
           count_consonant += 1

print("Total words:", count_words)
print("Total character without spaces:", count_char)
print("Total vowels:", count_vowel)
print("Total consonants:", count_consonant)



# 4.Take a string and:

# remove duplicate characters

# preserve order

sentence = "In the Stationery Shop the following week."

duplicate_char = ""

for char in sentence:
    if char not in duplicate_char:
        duplicate_char += char
        

print("Sentence without duplicate characters:", duplicate_char)



# 5.Check if two strings are anagrams ignoring case and spaces.

word1 = "tone"
word2 = "note"


# remove spaces and convert to lowercase
word1 = word1.replace(" ", "").lower()
word2 = word2.replace(" ", "").lower()


# check anagram
if sorted(word1) == sorted(word2):
    print("The two strings are anagrams:",)
else:
    print("Not anagrams.")



# SECTION 3: Lists & Tuples

# 6.Take a list of numbers:

# print second largest

# print product of all numbers

num_list = [2, 345, 674, 357, 8765, 43417, 327854]


largest = num_list[0]
second = num_list[0]

# print second largest
for number in num_list:
    if number > largest:
        second = largest
        largest = number
    elif number > second and number != largest:
        second = number

print("Second largest:", second)

# print product of all numbers
product = 1
for number in num_list:
    product *= (number)

print(product)


# 7.Split a list into even and odd numbers.

num_list = [1, 3, 5, 62, 33, 5534, 6866543, 232, 68, 90, 222, 345, 909, 100]

even_list = []
odd_list = []

for number in num_list:
  if number % 2 == 0:
    even_list.append(number)
  else:
    odd_list.append(number)

print("List of even:", even_list)
print("List of odd:", odd_list)
    

# 8.Convert a list to tuple, then set, then back to list (without duplicates).

num_list = [11, 345, 24, 54, 75, 87, 11, 34, 23, 234, 75, 23, 100, 23]

# convert list to tuple

number_tuple = tuple(num_list)
print("Tuple:", number_tuple)


# 8.comvert tuple to set(remove duplicates)(sets removes duplicates automatically)
number_set = set(number_tuple)
print("Set:", number_set)

# # remove duplicates
# unique = []
# for num in num_list:
#     if num not in unique:
#         unique .append(num)
# convert back to list

final = list(number_set)
print("List without duplicates:", final)



# SECTION 4: DICTIONARIES & SETS

# 9.Create a dictionary of students → marks:

# print students who passed (≥40)

# calculate average marks

# print highest scorer


students = {
    "Jasmine" : 65,
    "Rima" : 78,
    "Karan" : 56,
    "Arjun" : 87,
    "Samarth" : 49,
    "Krishna" :39,
    "Nisha" : 76

 }

highest_scorer = ""
highest_marks = 0

total = sum(students.values())
average = total / len(students)

print("Students who passed:")
for name, marks in students.items():
    if marks > highest_marks:
        highest_marks = marks 
        highest_scorer = name

    if marks >= 40:
        print(f"{name}: {marks}")
    

print("Highest scorer: ", highest_scorer)
print("Average:", average)



# 10.Count frequency of each word in a sentence using dictionary.

sentence = "You are now at solid intermediate beginner level. You get stuck and try to understand."
sentence = sentence.lower()
sentence = sentence.replace(".", "")


freq = {}

words = sentence.split()

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

print(freq)


# 11.Given two sets, find:

# union

# intersection

# difference

# symmetric difference

num1 = {3, 4, 54, 65, 6, 432, 67, 87, 2345, 5}
num2 = {54, 30, 100, 6, 67, 5, 432, 87, 222, 333, 5676 }

# union
num3 = num1.union(num2) # or num3 = num1 | num2
print(num3)

# intersection
num4 = num1.intersection(num2) # or num4 = num1 & num2
print(num4)

# difference
num5 = num1.difference(num2)  # or num5 = num1 - num2
print(num5)

# symmetric difference
num6 = num1.symmetric_difference(num2)  # or num6 = num1 ^ num2
print(num6)

"""
# SECTION 5: FUNCTIONS & RECURSION
# 12.Write a recursive function to find factorial.


def fact(n):
    # Base case
    if n == 0 or n == 1:
        return 1
    
    # recursive case
    return n * fact(n - 1)

#  test 
num = int(input("Enter a number:"))
print("Factorial:", fact(num))

"""

# 13.Write a function to check palindrome (string or number).

def is_palindrome(value):
    value = str(value) # convert number to string
    return value == value[::-1] # compare with reversed


# test
word = "level"
print("Is palindrome:", is_palindrome(word))

num = 121
print("Is palindrome:", is_palindrome(num))


# 14.Write a function to find GCD of two numbers.

def find_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# test
num1 = 48
num2 = 18

print("GCD:", find_gcd(num1, num2))


"""
# SECTION 6: Exception Handling

# 15.Take input of two numbers and divide:

# Handle division by zero

# Handle invalid input

try:
    num1 = int(input("Enter a first number:"))
    num2 = int(input("Enter a second number:"))


    result = num1 / num2 
    print("Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

except ValueError:
    print("Error: Please enter valid number only.")

except Exception as e:
    print("Something went worng:", e)

else:
    print("Calculation successful!")

finally:
    print("Program finished.")




# 16.Open a file safely:
# If file doesn’t exist, create it
    

filename = "data.txt"

try:
    with open(filename, "a") as file:
        file.write("File opened successfully.\n")
    print("File is ready.")

except Exception as e:
    print("Error:", e)



# SECTION 7: File Handling

# 17.Create contacts.txt:

# add contacts (name, phone)

# search by name

# delete a contact

import os

filenameilname = "contact.txt"

def add_contact():
    name = input("Enter name:")
    phone = input("Enter phone:")
    
    with open(filename, "a") as f:
        f.write(name + "," + phone + "\n")

    print("Contact added successfully!\n")


#  search contact
def search_contact():
    name_to_search = input("Enter name to search:")
    found = False

    if not os.path.exists(filename):
        print("No contacts found.\n")
        return
    
    with open(filename, "r") as f:
        for line in f:
            name, phone = line.strip().split(",")
            if name.lower() == name_to_search.lower():
                print(f"Found: {name} - {phone}\n")
                found = True
                break

    if not found:
        print("Contact not found.\n")


# Delete Contact
def delete_contact():
    name_to_delete = input("Enter name to delete: ")
    lines = []

    if not os.path.exists(filename):
        print("No contacts to delete.\n")
        return

    with open(filename, "r") as f:
        lines = f.readlines()

    with open(filename, "w") as f:
        for line in lines:
            name, phone = line.strip().split(",")
            if name.lower() != name_to_delete.lower():
                f.write(line)

    print("Contact deleted if it existed.\n")


# Menu
while True:
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.\n")      

"""
# 18.Create expenses.txt:

# write daily expenses

# read and calculate total and average  

# Write daily expenses
with open("expenses.txt", "w") as f:
    f.write("Food 8000\n")
    f.write("Health 3000\n")
    f.write("Education 10000\n")
    f.write("Other 10000\n")

# Read and calculate total & average
total = 0
count = 0

with open("expenses.txt", "r") as f:
    for line in f:
        category, amount = line.split()
        amount = int(amount)

        total += amount
        count += 1

average = total / count

print("Total expenses:", total)
print("Average expenses:", average)


# SECTION 8: OOP – Complete Mastery
# A. Class, Object, Constructor

# 19.Create class Person:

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

# 20.Create class Employee(Person):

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

# 21.Add private attribute __password to Employee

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

# 22.Create abstract class Shape with area() method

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

# 23.Create class Engine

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




# MINI PROJECT (Advanced)

# 24.Mini Library App

# Add / View / Issue / Return books

# Save to file

# Load from file

# Use OOP + file handling + exception handling + lists/dictionaries

import json

class Library:
    def __init__(self, filename="library.txt"):
        self.filename = filename
        self.books = {}
        self.load_from_file()

    def add_book(self, title, author):
        if title in self.books:
            print("Book already exists!")
        else:
            self.books[title] = {"author": author, "issued": False}
            print("Book added successfully.")

    def view_books(self):
        if not self.books:
            print("No books available.")
            return
        
        for title, info in self.books.items():
            status = "Issued" if info["issued"] else "Available"
            print(f"Title: {title}, Author: {info['author']}, Status: {status}")

    def issue_book(self, title):
        if title in self.books:
            if not self.books[title]["issued"]:
                self.books[title]["issued"] = True
                print("Book issued successfully.")
            else:
                print("Book already issued.")
        else:
            print("Book not found.")

    def return_book(self, title):
        if title in self.books:
            if self.books[title]["issued"]:
                self.books[title]["issued"] = False
                print("Book returned successfully.")
            else:
                print("Book was not issued.")
        else:
            print("Book not found.")

    def save_to_file(self):
        try:
            with open(self.filename, "w") as f:
                json.dump(self.books, f)
            print("Library saved successfully.")
        except Exception as e:
            print("Error saving file:", e)

    def load_from_file(self):
        try:
            with open(self.filename, "r") as f:
                self.books = json.load(f)
        except FileNotFoundError:
            self.books = {}
        except Exception as e:
            print("Error loading file:", e)


# ------------------ Testing ------------------

library = Library()

library.add_book("Python Basics", "John")
library.add_book("OOP Mastery", "Alice")

library.view_books()

library.issue_book("Python Basics")
library.view_books()

library.return_book("Python Basics")
library.view_books()

library.save_to_file()




# BONUS CHALLENGE

# 25.Simple Banking App

# Classes: BankAccount → SavingAccount

# Features: deposit, withdraw, interest, display balance

# File handling: save/load account details
import os

# ------------------ Classes ------------------

class BankAccount:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = float(balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("✅ Deposit successful.")
        else:
            print("❌ Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Invalid withdrawal amount.")
        elif amount > self.balance:
            print("❌ Insufficient balance.")
        else:
            self.balance -= amount
            print("💸 Withdrawal successful.")

    def display(self):
        print(f"\nAccount No: {self.acc_no}")
        print(f"Name: {self.name}")
        print(f"Balance: {self.balance:.2f}\n")

    def to_string(self):
        return f"{self.acc_no},{self.name},{self.balance}"

    @staticmethod
    def from_string(line):
        acc_no, name, balance = line.strip().split(",")
        return SavingAccount(acc_no, name, float(balance))


class SavingAccount(BankAccount):
    def __init__(self, acc_no, name, balance=0, interest_rate=5):
        super().__init__(acc_no, name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = (self.balance * self.interest_rate) / 100
        self.balance += interest
        print(f"💰 Interest added: {interest:.2f}")


# ------------------ Bank System ------------------

class BankSystem:
    def __init__(self, filename="accounts.txt"):
        self.filename = filename
        self.accounts = []
        self.load_accounts()

    def find_account(self, acc_no):
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                return acc
        return None

    def create_account(self):
        acc_no = input("Enter Account Number: ")
        if self.find_account(acc_no):
            print("❌ Account number already exists!\n")
            return
        name = input("Enter Name: ")
        try:
            balance = float(input("Enter Initial Balance: "))
        except ValueError:
            print("❌ Invalid balance input.\n")
            return
        self.accounts.append(SavingAccount(acc_no, name, balance))
        print("✅ Account created successfully!\n")
        self.save_accounts()

    def deposit_to_account(self, acc):
        try:
            amount = float(input("Enter deposit amount: "))
        except ValueError:
            print("❌ Invalid amount.\n")
            return
        acc.deposit(amount)
        self.save_accounts()

    def withdraw_from_account(self, acc):
        try:
            amount = float(input("Enter withdrawal amount: "))
        except ValueError:
            print("❌ Invalid amount.\n")
            return
        acc.withdraw(amount)
        self.save_accounts()

    def add_interest_to_account(self, acc):
        acc.add_interest()
        self.save_accounts()

    def display_account(self, acc):
        acc.display()

    def save_accounts(self):
        try:
            with open(self.filename, "w") as f:
                for acc in self.accounts:
                    f.write(acc.to_string() + "\n")
        except Exception as e:
            print("❌ Error saving accounts:", e)

    def load_accounts(self):
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename, "r") as f:
                for line in f:
                    self.accounts.append(BankAccount.from_string(line))
        except Exception as e:
            print("❌ Error loading accounts:", e)


# ------------------ Menu ------------------

def main():
    system = BankSystem()

    while True:
        print("\n===== 🏦 Simple Banking App =====")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Add Interest")
        print("5. Display Account")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            system.create_account()

        elif choice in ["2", "3", "4", "5"]:
            acc_no = input("Enter Account Number: ")
            acc = system.find_account(acc_no)

            if not acc:
                print("❌ Account not found.\n")
                continue

            if choice == "2":
                system.deposit_to_account(acc)
            elif choice == "3":
                system.withdraw_from_account(acc)
            elif choice == "4":
                system.add_interest_to_account(acc)
            elif choice == "5":
                system.display_account(acc)

        elif choice == "6":
            system.save_accounts()
            print("👋 Goodbye Rajani!")
            break

        else:
            print("❌ Invalid option. Try again.")


if __name__ == "__main__":
    main()