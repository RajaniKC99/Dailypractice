# DAY 5 

# SECTION 1 : LOGIC AND CONDITIONS

# 1. Write a program that takes three numbers and prints the largest one.
# (Do not use max())
"""
num1 = int(input("Enter a first number:"))
num2 = int(input("Enter a second number:"))
num3 = int(input("Enter a third number:"))

numbers = [num1, num2, num3]

largest = numbers[0]

for num in numbers:
    if largest < num:
        largest = num
print("Largest number:", largest)
"""
# 2.Check whether a given year is a leap year.
year = 2027

if(year % 400 == 0) or (year % 4 == 0 and year % 100 !=0):
    print("The year is a leap year. ")
else:
    print("The year is not a leap year.")


# SECTION 2: Loops & Patterns.
# 3.Print the following pattern:

# *
# **
# ***
# ****
# *****


for i in range(1, 6):
    print("*"* i)

# 4.Print the Fibonacci series up to n terms.


n = 6

a, b = 0, 1

print("Fibonacci series:")

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b


# SECTION 3: Strings (Logic-based)
# 5.Take a sentence and:

# remove all spaces

# count total characters


sentence = "If you cannot say something nice, donot say nothing at all."

# remove all spaces
print("\n")
no_spaces = sentence.replace(" ", "")
print(no_spaces)

# count total characters (excluding spaces)
char_count =len(sentence.replace(" ", ""))
print("The total characters is :",char_count)


# 6.Find the first non-repeating character in a string.
sentence = "If you cannot say something nice, do not say nothing at all."

for char in sentence:
    if char != " " and sentence.count(char) == 1:
        print("First non-repeatig character:", char)
        break



# SECTION 4: FUNCTIONS (IMPORTANT)
# 7. Write a function is_armstrong(n)
# Example: 153 → 1³ + 5³ + 3³ = 153

def is_armstrong(n):
    original = n
    digit_count = len(str(n))
    total  = 0

    while n > 0:
        digit = n % 10
        total += digit ** digit_count
        n //= 10
    return total == original

print(is_armstrong(153))
print(is_armstrong(370))
print(is_armstrong(123))


# 8.Write a function that checks whether a number is strong number
# (Sum of factorial of digits)

def calc_fact(num):
    original = num
    total = 0
    
    while num > 0:
        digit = num % 10
        
        fact = 1
        for i in range(1, digit + 1):
          fact *= i

        total +=  fact
        num //= 10

    return total == original

print(calc_fact(145))
print(calc_fact(123))

    
# SECTION 5: LISTS (INTERMEDIATE)
# 9.From a list of numbers:

# remove duplicate values

# keep original order

numbers = [34, 45, 64, 2, 45, 555, 32]

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)
    
print(unique)



# 10.Rotate a list to the right by 1 position
# Example: [1, 2, 3, 4] → [4, 1, 2, 3]
numbers = [1, 2, 3, 4]


last = numbers.pop()
numbers.insert(0, last)

print(numbers)


# SECTION 6: OOP (REAL UNDERSTANDING)
# 11. Create a class Book with:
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


#  12.Create a class Library that:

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


# 13. Mini Project (Very Important)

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


# Bonus Challenge (Optional)

# 14.Count frequency of each character in a string using a dictionary.

string = "Optional"
freq = {}

for ch in string:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print(freq)

