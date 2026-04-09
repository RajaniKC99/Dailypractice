# DAY 4 – PYTHON PRACTICE QUESTIONS

# SECTION 1: MIXED LOGIC (CONDITIONS + LOOPS)
# 1.Print all numbers between 1 and 100 that are:

# divisible by 4

# but not divisible by 8

for i in range(1, 101):
    if i % 4 == 0 and i % 8 != 0:
        print(i)
     


# 2.Write a program that finds the sum of digits of a given number.
# Example: 123 → 6

n = 7688
total = 0

while n > 0:
    digit = n % 10
    total += digit
    n = n // 10

print("Sum of digits:", total)


# SECTION 2: STRINGS(LOGIC-BASED)
# 3.Take a sentence from the user and:
# count words
# count characters(excluding spaces)
"""
sentence = input("Enter a sentence:")

# counting words
words_list = len(sentence.split())
print(f"The number of words is : {words_list}")

# counting characters
char_list = len(sentence.replace(" ", ""))
print(f"The number of characters is(excluding spaces): {char_list}")


# 4.Find the most repeated character in a string.
sentence = "If you cannot say something nice, dont say nothing at all."

sentence = sentence.lower().replace(" ", "")
most = max(sentence, key=sentence.count)
print(most, sentence.count(most))


#  or
sentence = "If you cannot say something nice, dont say nothing at all."

# convert to lowercase to avoid I vs i
sentence = sentence.lower()

char_count = {}

for char in sentence:
    if char != " ":        # ignore spaces
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

# find the most repeated character
most_repeated = max(char_count, key=char_count.get)

print("Most repeated character:", most_repeated)
print("Count:", char_count[most_repeated])


"""

# SECTION 3: FUNCTIONS (PROBLEM SOLVING)
# 5.Write a function is_perfect(n) that checks whether a number is a perfect number.
# Example: 6 → 1 + 2 + 3 = 6
def is_perfect(n):
    total = 0

    for i in range(1, n):
        if n % i == 0:
          total += i
    
    if total == n:
        return True
    else:
        return False

print(is_perfect(6))
print(is_perfect(28))
print(is_perfect(10))


# 6.Write a function that returns the second largest number in a list
# (Do not use sort())

def second_largest(numbers):
    largest = numbers[0]
    second = numbers[0]

    for num in numbers:
      if num > largest:
          second = largest
          largest = num
      elif num != largest and num > second:
          second = num

    return second
       
nums = [1, 44, 55, 66, 76, 98, 56, 100]


print("The second largest number is:", second_largest(nums))


# SECTION 4: LISTS & DICTIONARIES (COMBINED)

# 7.Given a list of words, create a dictionary that stores:

# word as key

# length of word as value


words = ["oblivious", "magnanimus", "gulible", "persuasive"]


word_lengths = {}

for word in words:
    word_lengths[word] = len(word)
print(word_lengths)


# 8.From a dictionary of students and marks:

# calculate average marks

# print students who scored above average

students = {
    "Isha" : 64,
    "Misha" : 76,
    "Mira" : 78,
    "Sira" : 50,
    "Lira" : 99
}
# calculate average marks
total =sum(students.values())
average_marks = total / len(students)

print("Average marks:", average_marks)
print("The students who scored above average:")

for name, marks in students.items():
    if marks > average_marks:
        print(f"{name} : {marks}")


# SECTION 5: OOP (CORE CONCEPTS)
# 9.Create a class Employee with:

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


# 10.Create a child class Manager that:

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
# 11.Create a class Rectangle with:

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


# 12.Create multiple objects and print their area and perimeter.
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
# 13.Student Result System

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


# Bonus (Optional)

# 14.Check whether two strings are anagrams.
word1 = "silent"
word2 = "listen"

#  convert both the strings into lowercase
word1 = word1.lower()
word2 = word2.lower()

# check if length is same
if(len(word1) == len(word2)):

    # sort the strings
    sorted_word1 = sorted(word1)
    sorted_word2 = sorted(word2)


# if sorted char arrays are same
    if(sorted_word1 == sorted_word2):
        print(word1 + " and " + word2 + " are anagram.")
    else:
        print(word1 + " and " + word2 + " are not anagram.")

else:
    print(word1 + " and " + word2 + " are not anagram.")