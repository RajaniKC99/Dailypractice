# DAY 8 – FULL PYTHON PRACTICE

# SECTION 1: BASICS + INPUT/OUTPUT
"""
# 1.Take two numbers from the user:

# print their sum

# print their difference

# print the product

# print "Both numbers are equal" if equal
 

num1 = int(input("Enter a first number:"))
num2 = int(input("Enter a second number:"))

print("Sum:", num1 + num2)

# their difference
difference = num1 - num2
if difference < 0:
    difference = - difference
print("Difference:", difference)

print("Product:", num1 * num2)

if num1 == num2:
    print("Both numbers are equal!")
else:
    print("Both numbers are not equal!")


# 2.Ask the user for age and gender, and print:

# "Adult Male", "Adult Female" if age ≥ 18

# "Minor Male", "Minor Female" otherwise

age = int(input("Enter your age:"))
gender = input("Enter your gender:").lower()

if age >= 18 and gender == "male":
    print("Adult Male")
elif age >= 18 and  gender == "female":
    print("Adult Female")
elif  age < 18 and gender == "male":
    print("Minor Male")
elif age < 18 and gender == "female":
    print("Minor Female")
else:
    print("Invalid gender")

    """


# SECTION 2: Loops + Conditions

# 3.Print all prime numbers between 1 and 50.

for num in range(2, 51):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num)


# 4.Print a pattern:

# 1
# 22
# 333
# 4444
# 55555

for i in range(1, 6):
    print(str(i) * i)

    # or
    # Nested loop
for i in range(1, 6):
    for j in range(i):
        print(i, end="")
    print()

    #  Using while loop
i = 1
while i <= 5:
    print(str(i) * i)
    i += 1

# 5.Take a number n and print factorial using a while loop.

n = 6
fact = 1
i = 1

while i <= n:
    fact *= i
    i += 1

print(f"Factorial of {n} is {fact}")


# SECTION 3: STRINGS
#6.Take a string and:

# count number of vowels and consonants

# count spaces

sentence = "The Japanese secret to a long and happy life."

count_vowels = 0
count_consonants = 0
count_spaces = 0
vowels = "AEIOUaeiou"

for char in sentence:
    if char in vowels:
            count_vowels += 1
    elif char == " ":
            count_spaces += 1
    elif char.isalpha(): 
            count_consonants += 1

print("Number of vowels:", count_vowels)
print("Number of consonants:", count_consonants)
print("Number of spaces:", count_spaces)
    

# 7.Check whether a string is a palindrome ignoring case and spaces.

word = "Never odd or even"

# remove spaces and convert to lowercase
clean_word = word.replace(" ", "").lower()

if(clean_word == clean_word[::-1]):
     print("A string is a palindrome.")
else:
     print("A string is not a palindrome.")

# 8.Reverse each word in a sentence but keep word order same.
# Example: "I love Python" → "I evol nohtyP"

sentence = "I still remember"

words = sentence.split() # split sentence into words
result = []

for word in words:
     result.append(word[::-1])  # reverse each word

final_sentence = " ".join(result)


print(final_sentence)


# SECTION 4: LISTS

# 9.Take a list of numbers and:

# find the second largest number

# find the sum of all even numbers


number_list = [3, 5, 6, 7, 4, 33, 54, 23, 75, 88, 89, 100, 26, 75]

largest = number_list[0]
second = number_list[0]

for num in number_list:
     if num > largest:
          second = largest
          largest = num
     elif num > second and num != largest:
          second = num
print("The second largest number:", second)

# sum of all even numbers
total = 0

for num in number_list:
     if num % 2 == 0:
          total += num
          print(num)
print("The sum of all even numbers.", total)


# 10.Given two lists, print common elements between them.
list1 = [1, 4, 5, 3, 2, 7, 8, 9, 55, 34, 200]
list2 = [2, 4, 200, 8, 1, 55, 97, 64, 5 ]
 
common = []
for num in list1:
     if num in list2:
          common.append(num)

print("Common elements:", common)

# 11.Rotate a list left by 2 positions.

number = [1, 2, 3, 4, 5, 6, 7]

for numbers in range(2):
    first = number.pop(0)
    number.append(first)
print(number)


# SECTION 5: DICTIONARIES

# 12.Create a dictionary of students and marks:

# Print students with marks ≥ 50

# Find average marks

student = {
     "Sanjog" : 78,
     "Barsha" : 45,
     "Shahid" : 89,
     "Kapil" : 36,
     "Kangana" : 67,
     "Sita" : 88
}
total_marks = sum(student.values())

average_marks = total_marks / len(student)

print("Average marks:", average_marks)


for name, marks in student.items():
     if marks >= 50:
          print(f"{name} : {marks}")



# 13.Take a sentence and create a dictionary:

# key = character

# value = frequency

# ignore spaces

sentence = "Difficult roads often lead to beautiful destinations."

freq = {}

for char in sentence:
    if char != " ": # ignore spaces
    
        if char in freq:
             freq[char] += 1
        else:
             freq[char] = 1

print(freq)
     

# SECTION 6: FUNCTIONS
# 14.Write a function is_armstrong(n) → checks Armstrong number.

def is_armstrong(n):
     original = n
     digit_count = len(str(n))
     total = 0

     while n > 0:
          digit = n % 10
          total += digit ** digit_count
          n //= 10
     return total == original

print(is_armstrong(234))
print(is_armstrong(370))
print(is_armstrong(123))

# 15.Write a function is_perfect(n) → checks perfect number.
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
print(is_perfect(45))
print(is_perfect(20))
     
# 16.Write a function remove_duplicates(lst) → returns list without duplicates
# (preserve order)
def remove_duplicates(lst):
    unique = []
    for item in lst:
          if item not in unique:
             unique.append(item)
    return unique 
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
print(remove_duplicates(numbers))


# SECTION 7: OOP
# 17.Create a class Student:

# attributes: name, marks (list)

# methods:

# total_marks()

# average_marks()

# result() → Pass if avg ≥ 40

class Student:
    def __init__(self, name , marks):
          self.name = name
          self.marks = marks

    def total_marks(self):
         return sum(self.marks)
    
    def average_marks(self):
         return sum(self.marks) / len(self.marks)
    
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
     Student("Rajkumar", [67, 78, 45, 87, 89, 100]),
     Student("Yamuna", [56, 67, 86, 34, 82, 88]),
     Student("Rajan", [34, 33, 39, 37, 37, 24])
]

for student in students:
     student.display()
     print("."*30)


# 18.Create a class Teacher that inherits from Student and adds:

# subject

# method display() that prints all details

class Student:
    def __init__(self, name , marks):
         self.name = name
         self.marks = marks

class Teacher(Student):
    def __init__(self, name, marks, subject):
          super().__init__(name, marks)
          self.subject = subject

    def display(self):
         print("Name:", self.name)
         print("Marks:", self.marks)
         print("Subject:", self.subject)

teachers  = [
     Teacher("Ram", [67, 78, 89], "Physics"),
     Teacher("Simran", [77, 88, 90], "Chemistry"),
     Teacher("Arijit", [82, 91, 85], "Mathematics")

]
for teacher in teachers:
     teacher.display()
     print("*"*30)



# 19.Create a class BankAccount:

# attributes: holder_name, balance

# methods: deposit(), withdraw(), display_balance()
class BankAccount:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
         self.balance += amount
         print(f"Deposited: {amount}")
         
    def withdraw(self, amount):
         if amount <= self.balance:
              self.balance -= amount
              print(f"Withdrawn: {amount}")
         else:
              print("Insufficient balance!")

    def display_balance(self):
         print("Holder name", self.holder_name)
         print("Balance:", self.balance)

acc1 = BankAccount("Kiara", 5678765)
acc1.display_balance()
acc1.deposit(6557)
acc1.withdraw(547)
print("^"*30)

acc2 = BankAccount("Shahid", 23456345)
acc2.display_balance()
acc2.deposit(2557)
acc2.withdraw(547)
print("^"*30)

acc3 = BankAccount("Preeti", 9876987)
acc3.display_balance()
acc3.deposit(9857)
acc3.withdraw(6547)
print("^"*30)


# 20.Create a class SavingsAccount:

# inherits from BankAccount

# adds interest_rate

# method add_interest()

class BankAccount:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance
    
class SavingsAccount(BankAccount):
    def __init__(self, holder_name, balance, interest_rate):
          super().__init__(holder_name, balance)
          self.interest_rate = interest_rate
        
    def add_interest(self):
         interest = self.balance * self.interest_rate
         self.balance += interest
         print(f"Interest added: {interest}")

    def display_balance(self):
         print("Holder name:", self.holder_name)
         print("Balance:", self.balance)
         print("Interest rate:", self.interest_rate)

savingaccount = [
     SavingsAccount("Neha", 456543, 0.10),
     SavingsAccount("Shreeya", 8767887, 0.12)

]
for account in savingaccount:
     account.display_balance()
     account.add_interest()
     print(":"*30)


#  MINI PROJECT (Combine Everything)
# 21. Simple Quiz + Score System

# Class Question:

# question, options, answer

# method check_answer(user_answer)

# Create 3–5 quiz objects, ask user, count score, print result.

# Uses: input, loops, conditions, functions, lists, OOP


class Question:
     def __init__(self, question, options, answer):
          self.question = question
          self.options = options 
          self.answer = answer

     def check_answer(self, user_answer):
          if user_answer.lower() == self.answer.lower():
               print("Correct answer!")
               return True
          else:
               print("Wrong answer")
               print("Correct answer:", self.answer)
               return False
     
     def display(self):
          print("\n"+ self.question)
          for option in self.options:
             print(option)

score = 0 
q1 = Question("What is the capital of Australia?", ["a) Sydney", "b) Melbourne", "c) Canberra", "d) Brisbane"], "c")



q2 = Question("Who wrote the national anthem of Nepal?", ["a) Laxmi Prasad Devkota", "b) Byakul Maila", "c) Madhav Ghimire", "d) Lekhnath Paudyal"], "b")


q3 = Question("Which gas do plants absorb from the atmosphere?", ["a) Oxygen", "b) Nitrogen", "c) Carbon Dioxide", "d) Hydrogen"], "c")

questions = [q1, q2, q3]

for q in questions:
     q.display()
     user_input = input("Enter your answer (a/b/c/d):")
     if q.check_answer(user_input):
          score += 1
     print("^" * 30)   

print("\n🎯 Your Final Score:", score, "/", len(questions))



# BONUS (Logic Booster)

# 22.Count how many words start with a vowel in a sentence.

sentence = "Discipline is choosing between what you want now and what you want most."
words = sentence.split()
vowels = "AEIOUaeiou"

count_vowels = 0 
for word in words:
     if word[0] in vowels:
       count_vowels += 1

print("The words that start with a vowel:", count_vowels)






# 23.Find second most frequent character in a string.

sentence = "Stay patient and trust your journey."
frequency = {}

# Step 1: Count frequency
for char in sentence:
     if char != " ":
          if char in frequency:
            frequency[char] =+ 1
     else: 
          frequency[char] = 1

# Step 2: Sort by frequency
sorted_chars = sorted(freq.items(), key = lambda x: x[1], reverse=True)


# Step 3: Get second most frequent
second_most = sorted_chars[1]

print("Second most frequent character:", second_most[0])
print("Frequency:", second_most[1])