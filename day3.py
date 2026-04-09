#Day 3

# SECTION 1: REVISION BASICS
# 1.Take a number from the user and print whether it is:

# divisible by 3

# divisible by 5

# divisible by both
"""
number = int(input("Enter a number:"))

if number % 3 == 0 or number % 5 == 0:
    print("The number is divisible by 3 and 5.")
elif number % 3 == 0:
    print("The number is divisible by 3.")
elif number % 5 == 0:
    print("The number is divisible by 5.")
else:
    print("The number is not divisible by 3 and 5.")


# SECTION 2: STRINGS
# 2.Take a string from the user and:

# Print its length

# Print it in uppercase

# Print it in reverse

quote = input("Enter a quote:")

print(len(quote))
print(quote.upper())
print(quote[::-1])
"""
# 3.Check whether a given word is a palindrome
# (Example: madam, level)

word = "kayak"

if(word == word[::-1]):
    print("The word is a plaindrome.")
else:
    print("The word is not a plaindrome.")


# SECTION 3: LOOPS + LOGIC
# 4.Print the sum of numbers from 1 to 100 using a loop.

total = 0
for i in range(1, 101):
    total += i
print("Sum:", total)

# 5.Print all prime numbers between 1 and 50.

for num in range(2, 51):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
           print(num)


# SECTION 4: FUNCTIONS
# 6.Write a function factorial(n) that returns the factorial of a number.
def factorial(n):
    fact  = 1
    for num in range(2, n + 1):
        fact *= num
    return  fact

number = factorial(8)
print(number)

# 7.Write a function count_vowels(word) that counts vowels in a string

def count_vowels(word):
    count = 0
    vowels = "aeiouAEIOU"
    for char in word:
        if char in vowels:
            count += 1
    return count

 
text = count_vowels("average")
print(text)


# SECTION 5: LISTS
# 8.Given a list:

# numbers = [2, 4, 6, 8, 10]


# Add one more number

# Remove one number

# Print the updated list
numbers = [2, 4, 6, 8, 10]

# adding one more number
numbers.append(12)
print(numbers)

# removing one number
numbers.remove(4)
print(numbers)


# 9.Write a program that:

# Takes 5 numbers from the user

# Stores them in a list

# Prints the average
"""
n1 = int(input("Enter a first number:"))
n2 = int(input("Enter a second number:"))
n3 = int(input("Enter a third number:"))
n4 = int(input("Enter a fourth number:"))
n5 = int(input("Enter a fifth number:"))

numbers = [n1, n2, n3, n4, n5]
# storing them in a list
print(numbers)

# printing the average
average = (n1 + n2 + n3 + n4 + n5) /5
print("Average:", average)

"""

# SECTION 6: DICTIONARY
# 10.Create a dictionary of students and marks.
# Print students who scored more than 50

student = {
    "Prajakta" : 90,
    "Ranvijay" : 78,
    "Rohit" : 100,
    "Rahul" : 40,
    "Ram" : 78,
    "Siya" : 56

}

for names, marks in student.items():
    if marks > 50:
        print(f"{names}: {marks}")


# SECTION 7: OOP (CONSTRUCTOR + METHOD)
# 11.Create a class Car with:

# attributes: brand, model, year

# a constructor (__init__)

# a method car_info() that prints car details

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def car_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)


# creating object
car_details = Car("Toyota", "Corolla", 2020)

# displaying info
car_details.car_info()


# 12.Create two objects of the Car class and display their info.
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def car_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)

# creating two objects
car_details1 = Car("Toyota", "Corolla", 2020)
car_details2 = Car("Mercedes-Benz", "C-Class", 2019)

# displaying info
car_details1.car_info()
car_details2.car_info()



# MINI PROJECT (IMPORTANT)
# 13.Bank Account System

# Create a class BankAccount

# Attributes: name, balance

# Methods:

# deposit(amount)

# withdraw(amount)

# display_balance()

class Bank_account():
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
     
    #  deposit
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")

        # withdraw
    def withdraw(self, amount):
        if amount <= self.balance:
          self.balance -= amount
          print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance.")
          


    def display_balance(self):
        print("Name:", self.name)
        print("Balance:", self.balance)

account = Bank_account("Rajani", 1884948)
account.display_balance()
account.deposit(5000)
account.withdraw(2000)


# Bonus Challenge

# 14.Count how many even and odd numbers are in a list. 

even_count = 0
odd_count = 0
number_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 56, 2433]

for numbers in number_list:
    if numbers % 2 == 0:
        even_count += 1
    else: 
        odd_count += 1

print("Even numbers", even_count)
print("Odd number:", odd_count )
        

    
