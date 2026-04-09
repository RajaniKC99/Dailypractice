# DAY 11 – INTERMEDIATE PYTHON MASTER PRACTICE (ALL CHAPTERS)
# SECTION 1: LOGIC WARM-UP

# 1.Take a number and print:

# count of even digits

# count of odd digits
"""
number = int(input("Enter a first number:"))
# number2 = int(input("Enter a second number:"))
# number3 = int(input("Enter a third number:"))

count_even = 0
count_odd = 0


while number > 0:
    digit = number % 10

    if digit % 2 == 0:
       count_even += 1
    else:
       count_odd += 1

    number //= 10



print("Count of even:", count_even)
print("Count of odd:", count_odd)

"""
# 2.Write a function is_palindrome_number(n) (no string conversion).
def is_palindrome_number(n):
   original = n
   reversed_num = 0

   while n > 0:
      digit = n % 10
      reversed_num = reversed_num * 10 + digit
      n //= 10

   return original == reversed_num


print(is_palindrome_number(121))
print(is_palindrome_number(123))
print(is_palindrome_number(1331))



# SECTION 2: Strings

# 3.Take a paragraph and:

# remove extra spaces

# count words

# find shortest word
paragraph = ("She said    it as if she were seeing the dentist or a therapist or the pushy "  
"refrigerator salesman who   had promised her and Walter a lifetime   guarantee "
"of cold milk  and crisp vegetables and   unspoiled cheese  if only they would "
"buy this brand-new model.")


# remove extra spaces
cleaned = " ".join( paragraph.split())

# solit into words (keep single spaces)
words = cleaned.split()

# count words
count_words = len(words)

# find shortest word
shortest = words[0]
for w in words:
   if len(w) < len(shortest):
      shortest = w
print("Paragraph without spaces:", cleaned )
print("Count words", count_words)
print("Shortest word:", shortest)



# 4.Replace all vowels in a string with *.

sentence = ("When you want something, all the universe conspires in helping you to achieve it.")

vowels = "aeiousAEIOU"
result = ""

for ch in sentence:
   if ch in vowels:
      result += "*"
   else:
      result += ch

print(result)



# SECTION 3: LISTS & SETS

# 5.From a list:

# find unique elements

# find frequency of each element

numbers = [2, 4, 5, 2, 5, 7, 8, 55, 344, 46, 2]


# find unique elements
unique = []
for item in numbers:
   if item  not in unique:
      unique.append(item)
print("Unique elements:", unique)

# find frequency
freq = {}
for item in numbers:
   if item in freq:
      freq[item] += 1
   else:
      freq[item] = 1
print("Frequency of each element:", freq)



# 6.Given two sets:

# find if one is subset of another

# find union & intersection

num1 = {2, 3, 5, 33, 6, 43, 6444, 63, 23, 68, 585}
num2 = {63, 6, 3, 2, 1, 585, 9, 10, 43, 33}

# subset of another

print(num1.issubset(num2))

# union
print(num1.union(num2))

# intersection
print(num1.intersection(num2))


# 7.From a dict of students → marks:

# print topper

# print average marks
students = {
   "Oasis" : 67,
   "Sajjan" : 98,
   "Sushant" : 45,
   "Suraj" : 79
}
topper_name = ""
topper_marks = 0

for name, marks in students.items():
   if marks > topper_marks:
      topper_marks = marks
      topper_name = name
print("Topper:", topper_name, "with marks:", topper_marks)

#  find average marks

total = sum(students.values())
average = total / len(students)

print("Average marks:", average)



# 8.Reverse a dictionary (values → keys).
number = {
   "Oasis" : 76,
   "Sajjan" : 92, 
   "Sushant" : 100,
   "Suraj" : 79
}
reversed_dict = {}

for key, value in number.items():
   reversed_dict[value] = key

print("Reversed Dictionary:", reversed_dict)


# SECTION 5: Functions + Recursion

# 9.Write a recursive function to find sum of digits.

def sum_of_digits(n):

   # base case
   if n == 0:
      return 0
   
   # recursive case
   return (n % 10) + sum_of_digits(n // 10)
  
print("Sum of digits:")
print(sum_of_digits(2454))
print(sum_of_digits(687))
print(sum_of_digits(7668))



# 10.Write a recursive function to calculate power(a, b).

def power(a, b):
   # base case
   if b == 0:
      return 1

   # recursive case
   return a * power(a, b - 1)

print(power(5, 8))
print(power(7, 8))


# SECTION 6: Exception Handling

# 11.Write a program that:

# takes integer input safely

# handles invalid input

# handles negative numbers
"""
try:
   num1 = int(input("Enter a first number:"))
   num2 = int(input("Enter a second number:"))


   #  handle negative numbers
   if num1 < 0 or num2 < 0:
      raise ValueError("Negative numbers are not allowed.")
    
   result = num1 / num2
   print("Result:", result)

except ValueError as ve:
   print("Error:", ve)

except ZeroDivisionError:
   print("Error: You cannot divide by zero.")

except Exception as e:
   print("Something went wrong:", e)

else:
   print("Calculation successful!")

finally:
   print("Program finished.")

"""

# SECTION 7: FILE HANDLING

# 12.Create todo.txt:

# add tasks

# show all tasks

# delete a task
"""
import os

FILENAME = "todo.txt"

def add_task():
   task = input("Enter a new task:")
   f = open(FILENAME, "a")
   f.write(task + "\n")
   print("Task added!\n")


def show_tasks():
   if not os.path.exists(FILENAME):
      print("No tasks found.\n")
      return
   f = open(FILENAME, "r")
   tasks = f.readlines()

   if not tasks:
      print("No tasks available.\n")
      return
   
   print("\nYour tasks:")
   for i, task in enumerate(tasks, start=1):
      print(f"{i}. {task.strip()}")

   print()


def delete_tasks():
   show_tasks()
   try:
      num = int(input("Enter task number to delete:"))

      f = open(FILENAME, "r")
      tasks = f.readlines()

      if num < 1 or num > len(tasks):
         print("Invalid task number.\n")
         return
      removed = tasks.pop(num - 1)

      f = open(FILENAME, "w")
      f.writelines(tasks)

      print(f"Removed: {removed.strip()}\n")

   except ValueError:
      print("Please enter a valid number.\n")   

def main():
    while True:
        print("====== TO-DO APP ======")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            delete_tasks()
        elif choice == "4":
            print("👋 Goodbye Rajani!")
            break
        else:
            print("❌ Invalid choice\n")


if __name__ == "__main__":
    main()

"""

# 13.Create scores.txt:

# write player names & scores

# print highest score
f = open("scores.txt", "w")
f.write("Rohit 39\n")
f.write("Dipendra 57\n")
f.write("Karan 45\n")
f.write("Shreya 77\n")
f.write("Priya 86\n")
f.close()

# read and find highest score
highest = 0
top_player = ""
f = open("scores.txt", "r")
for line in f:
   player_name, score = line.split()
   score = int(score)

   if score > highest:
      highest = score
      top_player = name
print("Highest score:", highest)
print("Top player:", top_player)



# SECTION 8: OOP – REAL DESIGN
# A. Base Class

# 14.Create class Vehicle:

# attributes: brand, speed

# method: show_info()
class Vehicle:
   def __init__(self, brand, speed):
      self.brand = brand
      self.speed = speed


   def show_info(self):
      print("BRAND:", self.brand)
      print("SPEED:", self.speed)


v = [ 
   Vehicle("Bugatti", "490 km/h"), 
   Vehicle("Koenigsegg", "322 km/h"),
   Vehicle("Lamborghini", "350 km/h"),
   Vehicle("Porsche", "330 km/h")
]

for names in v:
   names.show_info()
   print("-"* 23)



# B. INHERITANCE + POLYMORPHISM

# 15.Create class Bike(Vehicle):

# override show_info()

class Vehicle:
   def __init__(self, brand, speed):
      self.brand = brand
      self.speed = speed

   def show_info(self):
      print("Brand Name:", self.brand)
      print("Speed:", self.speed)

class Bike(Vehicle):
   def __init__(self, brand, speed):
      super().__init__(brand, speed)


   def show_info(self):
      print("Brand Name:", self.brand)
      print("Speed:", self.speed)

b = [
   Bike("Kawasaki", "400 km/h"),
   Bike("Suzuki", "299 km/h"),
   Bike("TVS", "160 km/h")
]

for names in b:
   names.show_info()
   print("*"* 20)


# C. ENCAPSULATION

# 16.Add private attribute __engine_no with getter & setter.

class Vehicle:
   def __init__(self, brand, speed, engine_no):
      self.brand = brand
      self.speed = speed
      self.__engine_no = engine_no


   def get_engine(self):
      return self.__engine_no
   
   def set_engine(self, engine_num):
      if len(engine_num) >= 8:
         self.__engine_no = engine_num
      else:
         print("Engine Number too short! ")


   def show_info(self):
      print("Brand name:", self.brand)
      print("Speed:", self.speed)
      print("Engine number: ******")

v = [
   Vehicle("Bugatti", "490 km/h", "JF57E-1234567"), 
   Vehicle("Koenigsegg", "322 km/h", "JF57E-1234567"),
   Vehicle("Lamborghini", "350 km/h", "JF57E-1234567"),
   Vehicle("Porsche", "330 km/h", "JF57E-1234567")
]
for names in v:
   names.show_info()
   print("___"* 10)


#  test getter and setter
print("Testing Getter and Setter")
v[0].set_engine("123")
v[0].set_engine("ENGINE987654321")
print("Update Engine No:", v[0].get_engine())



# D. Abstraction

# 17.Create abstract class Appliance with method power_usage().
from abc import ABC, abstractmethod
class Appliance(ABC):

   @abstractmethod
   def power_usage(self):
      pass

# 18.Create classes Fan and AC that implement it.
class Fan(Appliance):
   def power_usage(self):
      print("Fan uses about 75 watts.")


class Refrigerator(Appliance):
   def power_usage(self):
      print("Refrigerator uses about 150 watts.")



appliances = [Fan(), Refrigerator()]

for a in appliances:
   a.power_usage()



"""
# MINI PROJECT – REAL WORLD
# 19. To-Do List App (Console Version)

# Features:

# Add task

# View tasks

# Delete task

# Save to file

# Load from file

# Uses:
# ✔ OOP
# ✔ File handling
# ✔ Lists
# ✔ Functions
# ✔ Exceptions
import os

class TodoApp:
   def __init__(self, filename="todo.txt"):
      self.filename = filename
      self.tasks = []
      self.load_from_file()


   def add_task(self):
      task = input("Enter a new task:")
      if task.strip() == "":
         print("Task cannot be empty!")
      else:
         self.tasks.append(task)
         print("Task added successfully!\n")


   def view_tasks(self):
      if not self.tasks:
         print("No tasks found.\n")
         return
      print("\nYour Tasks:")
      print("-"*30)
      for i, task in enumerate(self.tasks, start=1):
         print(f"{i}. {task}")
      print("-"* 30)

   def delete_task(self):
      self.view_tasks()
      try:
         num = int(input("Enter task number to delet:"))
         if 1 <= num <= len(self.tasks):
            removed = self.tasks.pop(num - 1)
            print(f"Deleted: {removed}\n")
         else:
            print("Invalid task number!\n")
      except ValueError:
         print("Please enter a valid number!\n")


   def save_to_file(self):
      with open(self.filename, "w") as f:
         for task in self.tasks:
            f.write(task + "\n")
         print("Tasks saved to file.\n")



   def load_from_file(self):
      if os.path.exists(self.filename):
         with open(self.filename, "r") as f:
            self.tasks = [line.strip() for line in f]
                
            

def main():
   app = TodoApp()

   while True:
      print("\n===== To-Do LIST APP=====")
      print("1. Add Task")
      print("2. View Tasks")
      print("3. Delete Task")
      print("4. Save Tasks")
      print("5. Exit") 


      choice = input("Choose an option: ")

      if choice == "1":
            app.add_task()
      elif choice == "2":
            app.view_tasks()
      elif choice == "3":
            app.delete_task()
      elif choice == "4":
            app.save_to_file()
      elif choice == "5":
            app.save_to_file()
            print("Goodbye Rajani 👋")
            break
      else:
            print("Invalid choice. Try again!")


if __name__ == "__main__":
   main()

"""





# BONUS CHALLENGE

# 20.Build a Password Validator:

# At least 8 chars

# 1 uppercase

# 1 number

# 1 special char

password = (input("Enter your password:"))


has_upper = False
has_digit = False
has_special = False

special_chars = "!£$%^&*#@"

if len(password) < 8:
   print("Password must be at least 8 characters long.")
else:
   for ch in password:
      if ch.isupper():
         has_upper = True
      elif ch.isdigit():
         has_digit = True
      elif ch in special_chars:
         has_special = True

if has_upper and has_digit and has_special:
   print("Strong Password!")

else:
   print("Weak Password!")






