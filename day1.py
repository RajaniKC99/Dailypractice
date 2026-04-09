# DAY 1: VARIABLES & INPUT
# 1.Write a program that asks for your name and age and prints:
# Hello [name], you are [age] years old!
"""
name = input("What is your name?")
age = int(input("How old are you?"))

print(f"Hello {name}, you are {age} years old!")


# 2: Ask the user for two numbers and print their:

# sum

# difference

# product

# division


num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))

sum = num1 + num2
difference = num1 - num2
product = num1 * num2
division = num1 / num2


print(f"Sum: {sum}")
print(f"Difference: {difference}")
print(f"Product: {product}")
print(f"Division: {division}")


# CONDITIONS (IF/ELSE)
# 3.Write a program to check if a number is even or odd.

num = 35

if(num % 2 == 1):
    print("The number is odd.")
else:
    print("The number is even.")
#  or
num = 30
if(num % 2 == 0):
    print("The number is even.")
else:
    print("The number is odd.")


# 4.Ask the user for their marks and print the grade:

# 90+ → A

# 80+ → B

# 70+ → C

# below 70 → D

marks = int(input("Enter your marks:"))

if(marks >= 90):
    print("Your grade is A.")
elif(marks >= 80):
    print("Your grade is B.")
elif(marks >= 70):
    print("Your grade is C.")
else:
    print("Your grade is D.Better luck next time!")


# LOOPS
# 5.Print numbers from 1 to 50 using a for loop.

for i in range(1, 51):
    print(i)


# 6.Using a while loop, keep asking the user to enter a number until they enter 0.

while True:
    num = int(input("Enter a number(until you enter 0)."))

    if(num == 0):
        print("Quit!")
        break
    else:
        print("Enter again!")


# LISTS

# 7: Make a list of 5 fruits and:

# print the first and last item

# add a new fruit

# remove one fruit

# print the updated list

fruits = ["apple", "mango", "banana", "kiwi", "orange"]

# printing first and last items.
print(fruits[0])
print(fruits[-1])

# adding new fruit
fruits.append("watermelon")
print(fruits)

# removing one fruit 
(fruits.remove("apple"))
print(fruits)

# 8.Loop through a list of numbers and print only the numbers greater than 10.
numbers = [1, 4, 5, 6, 10, 11, 67, 54, 100, 567,345,343]

for n in numbers:
    if(n > 10):
        print(n)

        # OR
print([n for n in numbers if n > 10])


# 9.Ask the user for a sentence and:

# print the number of characters

# print it in uppercase

# print how many times the letter “a” appears
sentence = input("Write a sentence.")

# printing no. of characters
print(len(sentence))

# printing uppercase
print(sentence.upper())

print((sentence.count("a")))
"""

# 10.Check if a word is a palindrome (same forward and backward).
word = "madam"

if(word == word[::-1]):
    print("It is palindrome.")
else:
    print("It is not palindrome.")


# DICTIONARIES
# 11.Create a dictionary of 3 countries and their capitals.
# Print:

# all countries

# all capitals

# sentence like: “Nepal → Kathmandu”
countries = {
    "Nepal" : "Kathmandu",
    "USA" : "Washington",
    "South Korea" : "Seoul"

}

for country, capital in countries.items():
    print(f"{country} : {capital}")


# 12.Add a new country to your dictionary.
countries = {
    "Nepal" : "Kathmandu",
    "USA" : "Washington",
    "South Korea" : "Seoul"

}
countries["Japan"] = "Tokyo"
print(countries)


# 13.Write a function that takes a number and returns its square.
def number(a):
    return a ** 2
result = number(10)
print("Square:", result)


# 14.Write a function that takes a list of numbers and returns the largest number.
def largest_numbers(number):
    return max(number)
numb = [1, 89, 45, 900, 583, 3262,364,23]

result = largest_numbers(numb)
print(result)


# 15.Write a program that creates a text file named notes.txt and writes:
f = open("notes.txt", "w")
f.write("Hello!, I am learning python.")
f.close()

# 16.Read the same file and print its content.
f = open("notes.txt", "r")
data = f.read()
print(data)
f.close()



# OOP (CLASSES & OBJECTS)
# 17.Create a class Student with:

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


# 18.Create an object of the class and call the method.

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

# Mixed Questions
# 19: Write a program to count how many even numbers are in a list.

numbers = [1, 2, 3, 4, 5, 8, 7, 4, 88, 65, 80, 23, 35, 56, 66]


print(len([n for n in numbers if n % 2 == 0]))


# 20.Make a calculator using functions:

# add

# subtract

# multiply

# divide

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b
    
num1 = int(input("Enter first number:"))
num2 = int (input("Enter second number:"))



print("Sum:", add(num1, num2))
print("Subtract:", subtract(num1, num2))
print("Multiply:", multiply(num1, num2))
print("Divide:", divide(num1, num2))

