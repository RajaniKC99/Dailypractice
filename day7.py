# DAY 7 – FULL PYTHON PRACTICE (ALL CHAPTERS)
# SECTION 1: BASICS + CONDITIONS
# 1.Take a number from the user and print:

# "Even and Positive"

# "Odd and Positive"

# "Negative"
"""
number = int(input("Enter a number:"))

if number > 0 and number % 2 == 0:
    print("Even and Positive")
elif number > 0 and number % 2 != 0:
    print("Odd and Positive")
else:
    print("Negative")
"""

# SECTION 2: Loops + Logic

# 2.Print all numbers between 1 and 100 that are:

# divisible by 5

# but not divisible by 10

for num in range(1, 101):
    if num % 5 == 0 and num % 10 != 0:
        print(num)


# 3.Using a loop, calculate the product of digits of a number.
# Example: 123 → 1 × 2 × 3 = 6

num = 456

product = 1

while num > 0:
    digit = num % 10
    product *= digit 
    num //= 10


# or
num = "456"
product = 1

for digit in num:
    product *= int(digit)

print(product)


print("The product of the number:", product)

# SECTION 3: STRINGS (THINKING FOCUS)

# 4.Take a sentence and:

# count uppercase letters

# count lowercase letters

sentence = "You have to be deaf and blind to be Helen Keller."

upper_count = 0
lower_count = 0

for letter in sentence:
   if letter.isupper():
      upper_count += 1
   elif letter.islower():
      lower_count += 1

print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)

# 5.Check whether two strings are anagrams.
word1 = "earth"
word2 = "heart"

# convert both into lowercase
word1 = word1.lower()
word2 = word2.lower()

# check if  length is same
if len(word1) == len(word2) and sorted(word1) == sorted(word2):
    print(f"{word1} and {word2} are anagrams." )
else:
    print(f"{word1} and {word2} are not anagrams.")

# SECTION 4: Lists (Core Logic)

# 6.From a list of numbers:

# find the difference between largest and smallest
# (don’t use max() or min())

numbers = [45, 66, 32, 13, 777, 53, 245, 24, 67]

largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num 
    if num < smallest:
        smallest = num
print("largest:", largest)
print("Smallest:", smallest)
    
difference = largest - smallest

print("The difference between largest and smallest:", difference)

# 7.Split a list into even list and odd list.
number_list = [1, 3, 4, 2, 5, 66, 44, 64, 33, 78, 99, 67]

even = []
odd = []

for num in number_list:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)


print("Even numbers:", even)

print("Odd numbers:", odd)


# SECTION 5: Dictionaries (Applied Logic)

# 8.Given a sentence, create a dictionary of:

# word as key

# frequency as value
sentence = "Education was his religion and democracy his dream."
words = sentence.split()
freq = {}

for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

print(freq)


# 9.From a dictionary of products and prices:

# increase all prices by 10%
products = {
    "Book" : 500,
    "Mobile" : 40590,
    "Television" : 245768
}

for item, price in products.items():
    new_price = price + (price * 0.10)
    print(f"{item} : {new_price}")


# SECTION 6: Functions (Process Based)

# 10.Write a function is_sorted(lst) that checks whether a list is sorted.
def is_sorted(lst):
    return  lst == sorted(lst)

numbers = [2, 4, 1, 9, 7, 5, 3, 6, 8, 0]
print(is_sorted(numbers))


# 11.Write a function remove_vowels(word) that removes all vowels.
def remove_vowels(word):
    vowels = "aeiouAEIOU"
    result = ""
    for char in word:
        if char not in vowels:
            result += char
    
    return result

word = "Television"
print(remove_vowels(word))


# SECTION 7: OOP (Clear Thinking)

# 12.Create a class Account with:

# attributes: holder_name, balance

# methods:

# deposit(amount)

# withdraw(amount)

# show_balance()
class Account:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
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

    def show_balance(self):
        print("Holder name:", self.holder_name)
        print("Balance:", self.balance)

    def check_balance(self):
        return self.balance


acc1 = Account("Pheobe", 1234456)
acc1.deposit(6000)
acc1.withdraw(3000)
acc1.show_balance()
print("-"* 24)

acc2 =  Account("Ross", 34756)
acc2.deposit(10000)
acc2.withdraw(6000)
acc2.show_balance()
print("-"* 24)

acc3 =  Account("Monica", 56345)
acc3.deposit(15000)
acc3.withdraw(12000)
acc3.show_balance()
print("-"* 24)

# 13.Create a class SavingAccount that:

# inherits Account

# adds interest_rate

# method add_interest()
class Account:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance
    
class SavingAccount(Account):
    def __init__(self, holder_name, balance, interest_rate):
        super().__init__(holder_name, balance)
        self.interest_rate = interest_rate
    

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest added: {interest}")



    def display(self):
        print("Holder name:", self.holder_name)
        print("Balance:", self.balance)
        print("Interest rate:", self.interest_rate)

    
acc1 = SavingAccount("Chandler", 23456, 0.10)
acc1.display()
acc1.add_interest()
acc1.display()


# MINI PROJECT (ALL CHAPTERS COMBINED)
# 14. Simple Quiz System

# Class Quiz

# Attributes:

# question

# answer

# Method check_answer(user_answer)


class Quiz:
    def __init__(self, question, answer):
        self.question = question 
        self.answer = answer



    def check_answer(self, user_answer):
        if user_answer.lower() == self.answer.lower():
            print("Correct answer!")
        else:
             print("Wrong answer")
             print("Correct answer is:", self.answer)
            

    def display(self):
        print("Question:", self.question)
        
         
    
quizz1 = Quiz("What planet is known as the Red Planet?", "Mars")

quizz1.display()
user_input = input("Enter your answer:")
quizz1.check_answer(user_input)

