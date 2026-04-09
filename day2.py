# DAY 2
# SECTION 1: BASICS (VARIABLES, INPUT, OUTPUT)
# 1.Write a program that takes your name and age as input and prints:
"""
name = (input("What is your name?"))
age= int(input("How old are you?"))

print(f"Hello! {name}, you are {age} years old.")

# 2.Take two numbers from the user and print:

# Their sum

# Their difference

# Their product

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)


# SECTION 2: CONDITIONS (IF / ELSE)
# 3.Write a program that checks whether a number is:

# Positive
# Negative

# Zero
num = int(input("Enter number:"))

if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# 4.Ask the user for their marks and print:

# "Pass" if marks ≥ 40

# "Fail" otherwise

marks = int(input("What is your marks?"))

if marks >= 40:
    print("Congratulations! You have Passed.")
else:
    print("You have failed, Better luck next time!")

"""
# SECTION 3: LOOPS (FOR / WHILE)
# 5.Print numbers from 1 to 20 using a for loop.

for i in range(1, 21):
    print(i)



# 6.Print the multiplication table of 5 (5 × 1 to 5 × 10).
n = 5
for i in range(1, 11):
    print(n * i)

# 7.Using a while loop, print all even numbers between 1 and 20.

count = 1 

while count <= 20:
    if count % 2 == 0:
      print(count)
    count += 1


# SECTION 4: FUNCTIONS
# 8.Create a function square(num) that returns the square of a number.
def square(num):
    return num ** 2
result = square(18)
print(result)



# 9.Create a function is_even(num) that:

# Returns True if the number is even

# Returns False if the number is odd

def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False
number = is_even(8)
print(number)


#  OR

def is_even(num):
    return num % 2 == 0

print(is_even(8))



# SECTION 5: LISTS
# 10.Create a list of 5 favorite fruits.

# Print each fruit using a loop.

# creating a list
fruits = ["mango", "orange", "watermelon", "kiwi", "apple"]

# using loop

for items in fruits:
    print(items)

# OR
for i in range(len(fruits)):
    print(fruits[i])



# 11.Write a program that:

# Finds the largest number in a list
# (Do NOT use max()).

numbers = [1, 88, 99, 45, 1000, 9023, 89, 345]

largest_number = numbers[0]

for num in numbers:
    if num > largest_number:
        largest_number = num
        
print(largest_number)


# SECTION 6: DICTIONARY
# 12.Create a dictionary with:

# keys: name, age, city
# values: your own data
# Print each key and value using a loop.
person = {
    "name" : "Samarth",
    "age" : 27,
    "city" : "Delhi"

}
for key in person:
    
    print(key)
    
for value in person.values():
    
    print(value)

for keys, values in person.items():
    print(f"{keys} : {values}")



# SECTION 7: OOP (INTRODUCTION TO CLASSES)
# 13.Create a class Student with:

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



# 14.Create an object of the Student class and call the display() method.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

details = Student("Anita", 25)
details.display()
