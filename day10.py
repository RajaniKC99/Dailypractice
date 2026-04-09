# Day 10 – Python Real-World Master Practice (ALL Chapters)

# SECTION 1: Core Logic Warm-up

# 1.Take a number and:

# print sum of even digits

# print sum of odd digits
"""
num = int(input("Enter a number:"))

sum_even = 0
sum_odd = 0

while num > 0:
    digit = num % 10 # get last digit

    if digit % 2 == 0:
        sum_even += digit

    else:
        sum_odd += digit

    num = num // 10   # remove last digit


   
print("Sum of even digit:", sum_even)
print("Sum of odd digits:", sum_odd)
"""


# 2.Write a function is_strong(n)
# → checks Strong Number (sum of factorial of digits)


def is_strong(n):
    original = n 
    total = 0

    while n > 0:
        digit = n % 10
        
        fact = 1
        for i in range(1, digit + 1):
            fact *= i


        total += fact
        n //=  10 
    return total == original
    
print(is_strong(123))
print(is_strong(145))


# SECTION 2: STRINGS & DATA TYPES

# 3.Take a paragraph and:

# remove all numbers

# count words

# find longest word

paragraph = "A Thousand Splendid Suns is a novel by Khaled Hosseini, " \
"published in 2007. It’s a powerful, emotional story set in Afghanistan, " \
"focusing on the lives of women across decades of war and social change."

# remove numbers
no_numbers = ""
for ch in paragraph:
    if ch not in "0123456789":
        no_numbers += ch

# count words
words = no_numbers.split()
count_words = len(words)

# find longest word
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print("Without numbers:", no_numbers)
print("Word count:", count_words)
print("Longest word:", longest)


# 4.Check whether two sentences are same ignoring case & spaces.

sentence1 = "An illegitimate child who grows up feeling unwanted and is forced into a difficult marriage."
sentence2 = "a younger, educated girl whose life is torn apart by war."

# Step 1: Make both lowercase
s1 = sentence1.lower()
s2 = sentence2.lower()

# Step 2: Remove spaces
s1 = s1.replace(" ", "")
s2 = s2.replace(" ", "")

# Step 3: Compare
if s1 == s2:
    print("Sentences are the SAME (ignoring case & spaces)")
else:
    print("Sentences are DIFFERENT")


# SECTION 3: LISTS, TUPLES, SETS

# 5.From a list:

# remove duplicates

# sort manually (no sort())

# step 1
nums = [2, 4, 5, 6, 4, 6, 7, 8, 9,66, 55]
unique = []

for num in nums:
    if num  not in unique:
        unique.append(num)

print("List without Duplicates:", unique)

#  step 2
for i in range(len(unique)):
    for j in range(i + 1, len(unique)):
        if unique[i] > unique[j]:
            unique[i], unique[j] = unique[j], unique[i]

print("Manually sorted:", unique)



# 6.Given two sets, find:

# symmetric difference

# subset check

num1 = {3, 6, 8, 9, 33, 67, 90, 78}
num2 = {55, 78, 9, 0, 33, 86, 34, 65}



# symmetric difference
# sym_diff = num1.symmetric_difference(num2)
# or
sym_diff = num1 ^ num2
print(sym_diff)

# subset check
print(num1.issubset(num2))



# SECTION 4: DICTIONARIES
# 7.Create a dictionary of products → price

# Apply GST 13% to all prices

# Print updated dictionary

products = {
    "Laptop" : 120000,
    "Television" : 89000,
    "Refrigerator" : 150000,
    "Microwave" : 57000
}

for product, price in products.items():
    new_price = price + (price * 0.13)
    print(f"{product} : {new_price}")


# 8.Find the second highest value in a dictionary.

def second_highest_from_dict(d):
    highest = float("-inf")
    second = float("-inf")

    for value in d.values():
        if value > highest:
            second = highest
            highest = value
        elif value != highest and value > second:
            second = value

    return second


scores = {
    "A": 88,
    "B": 95,
    "C": 91,
    "D": 99,
    "E": 90
}

print("Second highest value:", second_highest_from_dict(scores))




# SECTION 5: FUNCTIONS + MODULES
# 9.Write a function that returns:

# min

# max

# average

# count


def func(numbers):
    max = numbers[0]
    mini = numbers[0]
    total = 0
    count = 0

    for num in numbers:
        if num > max:
            max = num
        if num < mini:
            mini = num
        total += num
        count += 1   # ← count each number
    
    average = total / count
    return max, mini, average, count

num_list = [87656, 479348, 8347749, 83744, 9273, 9384, 26849, 926394, 294754]
maximum, minimum, avg, count_all = func(num_list)

print("Maximum number:", maximum)
print("Minimum number:", minimum)
print("Average:", avg)
print("Count:", count_all)


# 10.Create your own module utils.py with:

# one number function

# one string function
# Import and use it in another file.

# utlis.py
# number function 
def square(n):
    return n * n

#  string function
def reverse_string(text):
    return text[::-1]


"""
# SECTION 6: EXCEPTION HANDLING
# 11.Write a program that safely:

# takes number input

# handles invalid input

# handles division by zero

try:
    num1 = int(input("Enter a first number:"))
    num2 = int(input("Enter a second number:"))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide by zero." )

except ValueError:
    print("Error: Please enter valid number only.")

except Exception as e:
    print("Something went worng:", e)

else:
    print("Calculation successful!")

finally:
    print("Program finished.")

"""

# SECTION 7: FILE HANDLING (REAL USE)
# 12.Create expenses.txt:

# write daily expenses

# read and calculate total

f = open("expenses.txt", "w")
f.write("Rice 80\n")
f.write("Vegetables 100\n")
f.write("Salt 10\n")
f.write("Sugar 10\n")
f.write("Milk 110\n")
f.close()


f = open("expenses.txt", "r")

total = 0
for line in f:
    item, price = line.split()
    total += int(price)

f.close()   
print("Total Expenses:", total)


"""
# 13.Create users.txt:

# save username & password

# read and validate login

# step 1: save username and password
f = open("users.txt", "w")
f.write("razzneekc@gmail.com, rajanikc123456\n")
f.close()


# Step 2: Take login input
username = input("enter username:")
password = input("Enter password:")

# Step 3: Read and validate
f = open("users.txt", "r")
found = False

for line in f:
    saved_user, saved_pass = line.strip().split(",")

    if username == saved_user and password == saved_pass:
        found = True
        break

f.close()

# step 4: result

if found:
    print("Login successful")

else:
    print("Invalid username or password")

"""

# SECTION 8: OOP – FULL MASTERY 

# A. Encapsulation

# 14.Create class User with:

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

# 15.Create class Admin(User):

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

# 16.Create abstract class Payment with:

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

# 18.Create class CPU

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


# MINI PROJECT – REAL APP
# 20. Expense Tracker App

# Features:

# Add expense

# View all

# Save to file

# Load from file

# Total monthly expense

# Uses:
# ✔ OOP
# ✔ File handling
# ✔ Functions
# ✔ Exceptions
# ✔ Lists & dicts
"""
import os

class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount

    def to_string(self):
        return f"{self.category},{self.amount}"

    @staticmethod
    def from_string(line):
        category, amount = line.strip().split(",")
        return Expense(category, float(amount))


class ExpenseTracker:
    def __init__(self, filename="expenses.txt"):
        self.filename = filename
        self.expenses = []
        self.load_from_file()

    def add_expense(self):
        try:
            category = input("Enter category (Food/Rent/Travel/etc): ")
            amount = float(input("Enter amount: "))
            self.expenses.append(Expense(category, amount))
            print("✅ Expense added.\n")
        except ValueError:
            print("❌ Amount must be a number.\n")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses found.\n")
            return

        print("\n--- All Expenses ---")
        for e in self.expenses:
            print(f"{e.category} → {e.amount}")
        print()

    def save_to_file(self):
        with open(self.filename, "w") as f:
            for e in self.expenses:
                f.write(e.to_string() + "\n")
        print("💾 Saved to file.\n")

    def load_from_file(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r") as f:
            for line in f:
                self.expenses.append(Expense.from_string(line))

    def total_monthly_expense(self):
        total = sum(e.amount for e in self.expenses)
        print(f"\n📊 Total Monthly Expense: {total}\n")


def main():
    tracker = ExpenseTracker()

    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Save to File")
        print("4. Show Total Monthly Expense")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.save_to_file()
        elif choice == "4":
            tracker.total_monthly_expense()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice.\n")


if __name__ == "__main__":
    main()


"""

# BONUS MASTER CHALLENGE

# 21.Build a Library Management System:

# Store books in file

# Add / Issue / Return books

# Use OOP + file handling
import os

class Book:
    def __init__(self, book_id, title, author, is_issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = is_issued

    def to_string(self):
        return f"{self.book_id},{self.title},{self.author},{self.is_issued}"

    @staticmethod
    def from_string(line):
        book_id, title, author, is_issued = line.strip().split(",")
        return Book(book_id, title, author, is_issued == "True")


class LibraryManager:
    def __init__(self, filename="library.txt"):
        self.filename = filename
        self.books = []
        self.load_books()

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        self.books.append(Book(book_id, title, author))
        print("✅ Book added!\n")

    def view_books(self):
        if not self.books:
            print("No books available.\n")
            return
        print("\n📚 Book List:")
        for b in self.books:
            status = "Issued" if b.is_issued else "Available"
            print(f"{b.book_id} | {b.title} | {b.author} | {status}")
        print()

    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")
        for b in self.books:
            if b.book_id == book_id:
                if b.is_issued:
                    print("❌ Book already issued.\n")
                else:
                    b.is_issued = True
                    print("📕 Book issued successfully!\n")
                return
        print("❌ Book not found.\n")

    def return_book(self):
        book_id = input("Enter Book ID to return: ")
        for b in self.books:
            if b.book_id == book_id:
                if not b.is_issued:
                    print("❌ Book is not issued.\n")
                else:
                    b.is_issued = False
                    print("📗 Book returned successfully!\n")
                return
        print("❌ Book not found.\n")

    def save_books(self):
        with open(self.filename, "w") as f:
            for b in self.books:
                f.write(b.to_string() + "\n")
        print("💾 Data saved to file!")


    def load_books(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r") as f:
            for line in f:
                self.books.append(Book.from_string(line))


def main():
    manager = LibraryManager()

    while True:
        print("\n===== 📚 Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Save & Exit")

        choice = input("Choose option: ")

        if choice == "1":
            manager.add_book()
        elif choice == "2":
            manager.view_books()
        elif choice == "3":
            manager.issue_book()
        elif choice == "4":
            manager.return_book()
        elif choice == "5":
            manager.save_books()
            print("👋 Goodbye Rajani!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
