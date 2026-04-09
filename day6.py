# DAY 6 – FULL PYTHON REVISION (ALL CHAPTERS)
# SECTION 1: BASICS (THINKING FIRST)
# 1.Take two numbers from the user and:

# print the larger number

# print the difference between them
"""
num1 = int(input("Enter a first number:"))
num2 = int(input("Enter a second number:"))

numbers = [num1, num2]

larger = numbers[0]

for num in numbers:
    if larger < num:
        larger = num
print("Larger number:", larger)

# printing difference
difference = num1 - num2
if difference < 0:
    difference = -difference
print("Difference:",difference)

"""
# SECTION 2: CONDITIONS + LOOPS
# 2.Print all numbers between 1 and 50 that are:

# divisible by 3

# but not divisible by 6

for num in range(1, 51):
    if num % 3 == 0 and num % 6 != 0:
        print(num)
    

# 3.Count how many numbers between 1 and 100 are divisible by 7.

count = 0
for num in range(1, 101):
    if num % 7 == 0:
        count += 1

print("Total numbers divisible by 7:", count)



# SECTION 3: STRINGS (LOGIC FOCUS)

# 4.Take a word and:

# check if it is a palindrome

# count how many vowels it has

word = "Paradygm"

if(word == word[::-1]):
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")

# count
count = 0
vowels = " aeiouAEIOU"

for char in word:
    if char in vowels:
        count += 1
print("Number of vowels:",count)

# 5.Find the first repeated character in a string.
word = "Repetition"

for char in word:
    if word.count(char) > 1:
        print("The first repeated string:", char)
        break

# SECTION 4: LISTS
# 6.Take 5 numbers from the user, store them in a list, and:

# print the list

# print the smallest number (don’t use min())
"""
num1 = int(input("Enter a first number:"))
num2 = int(input("Enter a second number:"))
num3 = int(input("Enter a third number:"))
num4 = int(input("Enter a fouth number:"))
num5 =  int(input("Enter a fifth number:"))

numbers =[num1, num2, num3, num4, num5]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num
print("The smallest number:", smallest)
"""

# 7.Merge two lists and remove duplicate values.
list1 = [2, 34, 56, 53, 78]
list2 = [ 6, 44,76, 45, 23]

merged = list1 + list2

unique = []

for num in merged:
    if num not in unique:
        unique.append(num)
print(unique)


# SECTION 5: DICTIONARIES

# 8.Create a dictionary of students and marks and:

# print students who scored below 40

# calculate average marks
student = {
    "Genelia" : 29,
    "Ritesh" : 39,
    "Kapil" : 100,
    "Archana" : 35,
    "Rajani" : 30
}
total = sum(student.values())
average = total / len(student)

print("Average marks:", average)
print("The students who score below 40:")

for name, marks in student.items():
    if marks < 40:
        print(f"{name} : {marks}")


# SECTION 6: FUNCTIONS (VERY IMPORTANT)
# 9.Write a function count_digits(n) that returns how many digits are in a number.

def count_digits(n):
    count = len(str(n))
    return count
print("The number of digits:")
print(count_digits(1234))



# OR
def count_digits(n):
    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count

print(count_digits(1234))


# 10.Write a function reverse_list(lst) that returns the reversed list
# (Don’t use reverse() or slicing)
def reverse_list(lst):
    reversed_list = []
    for item in lst:
        reversed_list.insert(0, item)
    return reversed_list

numbers = [1, 2, 3, 4, 5, 6]

print(reverse_list(numbers))

# SECTION 7: OOP (CORE UNDERSTANDING)

# 11.Create a class Person with:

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


# 12.Create a class Teacher that:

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
# 13. Student Management System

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


    
# BONUS (Logic Booster)

# 15.Count frequency of each word in a sentence using a dictionary.
sentence = "Music for too many hours can be a sign of depression, music is widely used as a healthy coping mechanism for stress"

words = sentence.lower().split()

freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

print(freq)