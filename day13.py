# DAY 13 – FULL PYTHON MASTER PRACTICE (ALL CHAPTERS)

"""
# SECTION 1: Basics & Conditions

# 1.Take 3 numbers from the user and print:

# largest

# smallest

# middle value
# (Do not use sort() or min()/max())

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter third number:"))

# find largest
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

# find smallest

if a <= b and a <= c:
    smallest = a
elif b <= a and b <= c:
    smallest = b
else:
    smallest = c

# middle

middle = a + b + c - smallest  - largest

print("Largest number:", largest)
print("Smallest number:", smallest)
print("Middle number:", middle)



# 2.Ask the user for age and gender:

# Print "Adult Male", "Adult Female", "Minor Male", "Minor Female" based on input.


age = int(input("Enter your age:"))
gender = input("Enter your gender:")


if age >= 18 and gender == "male":
    print("Adult Male")

elif age < 18 and gender == "male":
    print("Minor Male")


elif age >= 18 and gender == "female":
    print("Adult female")

elif age < 18 and gender == "female":
    print("Minor female")

else:
    print("Invalid input")



# SECTION 2: Loops & Logic

# 3.Print all numbers 1–100 divisible by 4 or 6 but not both.

for i in range(1, 101):
    if (i % 4 == 0 or i % 6 == 0) and not  (i % 4 == 0 and i % 6 == 0) :
        print(i)



# 4.Calculate sum of factorial of digits of a number (Strong number check).

num = int(input("Enter a number:"))
original = num
total = 0

while num > 0:
    digit = num % 10
    fact = 1


    for i in range(1, digit + 1):
        fact = fact * i

    total = total + fact
    num = num // 10

if total == original:
    print(original, "is a Strong Number")

else:
    print(original, "is not a Strong NUmber")




# 5.Generate Fibonacci series up to n terms (function-based).

num = int(input("Enter a number"))
a, b = 0, 1


for i in range(n):
    print(a, end = " ")
    a, b = b, a + b


"""
# SECTION 3: Strings

# 6.Take a paragraph:

# Remove punctuation

# Count words

# Count uppercase letters

# Count vowels & consonants
import string
paragraph = "Nepal is a landlocked country nestled in the heart of the Himalayas, " \
"home to eight of the world's ten highest peaks, including Mount Everest " \
"the tallest mountain on Earth. Despite its small size, Nepal boasts extraordinary " \
"geographic and cultural diversity, ranging from the subtropical lowlands of the Terai to " \
"the icy heights of the high Himalayas." 



# Remove punctuation


clean_paragraph = ""
for ch in paragraph:
    if ch not in string.punctuation:
        clean_paragraph += ch

# Count words
count_words = len(clean_paragraph.split())

# Count uppercase letters, vowels, consonants
count_uppercase = 0
count_vowels = 0
count_consonants = 0
vowels = "AEIOUaeiou"

for ch in paragraph:
    if ch.isupper():
        count_uppercase += 1

    if ch.isalpha():
        if ch in vowels:
            count_vowels += 1
        else:
            count_consonants += 1




print("Count words:", count_words)
print("Count uppercase:", count_uppercase)
print("Count vowels:", count_vowels)
print("Count consonants", count_consonants)


# 7. Take a sentence and:

# Count each word frequency
# Print the most repeated word

sentence = "If you cannot say something nice dont say nothing at all."


# remove punctuation 
punctuation = "!.,?;:'\"£$%^&*()-_"
clean = ""
for ch in sentence:
    if ch not in punctuation:
        clean += ch.lower()
words = clean.split()

# count each word frequency
freq = {}

for word in words:
     if word in freq:
         freq[word] += 1
     else:
         freq[word] = 1

most_repeated = ""
highest_count = 0
for word, count in freq.items():
    if count > highest_count:
        highest_count = count
        most_repeated = word

print("Word frequencies:", freq)
print("Most repeated word:", most_repeated)
print("Highest count:", highest_count)


# 8. Write a function that takes a string and returns it with every word capitalized and all spaces replaced with _
sentence = "Kathmandu is currently ranked the second most polluted city in the world."

def new_sentence(text):
    capitalized = text.title()
    result = capitalized.replace(" ", "-")
    return result

output = new_sentence(sentence)
print(output)


#  SECTION 4: LISTS, TUPLES, DICTIONARIES & SETS
# 9. Given a list of numbers, remove duplicates without using set(), keeping original order
num_list = [1, 3, 2, 5, 67, 87, 542, 2, 4, 6, 5, 67, 1, 3]

unique = []

for num in num_list:
    if num not in unique :
        unique.append(num)

print("List without duplicates:", unique)

# 10. Create a dictionary of 5 students with their marks, then:

# Print the student with highest marks
# Print students who failed (marks < 40)

student = {
    "Justin" : 39,
    "Mike" : 76,
    "William" : 98,
    "Rachel" : 27,
    "Ross" : 65
} 

highest_marks = 0
top_student = ""

for name, marks in student.items():
    # Track highest marks
    if marks > highest_marks:
        highest_marks = marks
        top_student = name
        
 # Print failed students
    if marks < 40:
        print(f"{name} failed with {marks} marks")

print(f"Highest marks: {top_student} with {highest_marks} marks")


# 11. You have two lists — find:

# Common elements (intersection)
# Elements only in first list (difference)
# (Without using set operations)

num1 = [3, 5, 2, 4, 1, 6, 7, 10, 8, 9]
num2 = [11, 13, 6, 3, 5, 15, 2, 16, 1, 8]

# Common elements (intersection)
common = []
common = []
for num in num1:
    if num in num2:
        common.append(num)

# Elements only in first list (difference)
only_in_num1 = []
for num in num1:
    if num not in num2:
        only_in_num1.append(num)
print("Common elements:", common)
print("Only in first list:", only_in_num1)

"""
# SECTION 5: Exception Handling
# 12. Ask the user to enter a number between 1–10:

# Raise a custom exception OutOfRangeError if it's outside 1–10
# Handle ValueError if they type a word instead of number
# Use finally to print "Input process complete"


# Step 1 — Define custom exception first
class OutOfRangeError(Exception):
    pass
# Step 2 — Use try/except/finally
try:
    user = int(input("Enter a number between 1-10:"))

    if user < 1 or user > 10:
         raise OutOfRangeError("Number is out of range!")


except ValueError:
    print("Error: Please a valid number instead of word.")

except OutOfRangeError as e:
    print(f"Error: {e}")

finally:
    print("Input process complete.")


"""
# 13. Open a file that does not exist and handle the error gracefully using try/except/else/finally

try:
    f = open("demofile.txt", "r")
except FileNotFoundError:
    print("Error: File not found!")
else:
    content = f.read()
    print("File content:", content)
    f.close()
finally:
    print("File process complete.")

"""
# SECTION 6: File Handling
# 14. Write a program that:

# Takes student name and marks from the user
# Writes them to students.txt
# Reads the file and prints all records
# Appends a new student without deleting old ones
try:
   f = open("students.txt", "w")
   name = (input("Enter a student name:"))
   marks = (int(input("Enter marks:")))
   f.write(f"{name}: {marks}\n")
finally:
    f.close()

# read and print them 
try:
    f = open("students.txt", "r")
    print("Students in file:")
    print(f.read())
finally:
    f.close()

# appends a new student
try:

    f = open("students.txt", "a")
    name = (input("Enter a student name:"))
    marks = (int(input("Enter marks:")))
    f.write(f"{name}: {marks}\n")
finally:
    f.close()

# read again to confirm append worked
try:
    f = open("students.txt", "r")
    print("Updated students in file:")
    print(f.read())
finally:
    f.close()

"""
# 15. Count the number of lines, words, and characters in a text file named story.txt
# (Create the file in your program first with at least 3 lines of text)
try:

    f = open("story.txt", "w")
    f.write("Balen Shah is a Nepalese engineer, rapper,\n")
    f.write("and politician who became widely known after winning the\n")
    f.write("2022 mayoral election of Kathmandu as an independent candidate.")

finally:
    f.close()

    # read file and count lines, words, characters
try:
    f = open("story.txt", "r")
    content = f.read()

    # count lines
    lines = content.split("\n")
    coutn_lines = len(lines)
    
    # count words
    words = content.split()
    count_words = len(words)

    # count characters
    punctuation = "!.,?;:'\"£$%^&*()-_"
    count_chars = 0
    for char in sentence: 
        if char not in punctuation:
            count_chars += 1

    print("Number of lines:", coutn_lines)
    print("Number of words:", count_words)
    print("Number of characters:", count_chars)

finally:
    f.close()


# SECTION 7: OOP — Classes & Objects
# 16. Create a class BankAccount with:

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


# 17. Create a parent class Animal with a method speak()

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



# SECTION 8: Bonus Challenge 🌟
# 18. Build a mini Student Grade Book that combines everything:

# Use a class Student with name, marks list
# Save all students to a file gradebook.txt
# Handle exceptions for bad input
# Read back and display a formatted report with grade (A/B/C/D/F)
import os 

class Student:
    def __init__(self, name, marks):
       self.name = name 
       self.marks = marks


    def average(self):
        return sum(self.marks) / len(self.marks)
    
    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"

    def save_to_file(self):
        with open("gradebook.txt", "a") as f:
            f.write(f"Name: {self.name}\n")
            f.write(f"Marks: {self.marks}\n")
            f.write(f"Average: {self.average():.2f}\n")
            f.write(f"Grade: {self.grade()}\n")
            f.write("-"* 30 + "\n")

    def __str__(self):
        return(f"Student: {self.name} | "
               f"Average : {self.average():.2f} | "
                f"Grade   : {self.grade()}")
    

# ── Input & Exception Handling ──
students = []
while True:
    try:
        name = input("Enter student name (or done to finish):")
        if name.lower() == "done":
            break

        marks_input = input("Enter marks separated by spaces:")
        marks = [int(m) for m in marks_input.split()]

        if not marks:
            raise ValueError("Marks list cannot be empty!")
        
        student = Student(name, marks)
        student.save_to_file()
        students.append(student)
        print(f"{student}\n")
    except ValueError as e:
        print(f"Invalid input: {e}\n")

 # ── Read Back & Display Report ──
try:
    print("\n" + "=" * 30)
    print("   STUDENT GRADE REPORT")
    print("=" * 30)   
    with open("gradebook.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("No gradebook found!")   



