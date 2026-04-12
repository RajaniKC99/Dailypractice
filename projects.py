# MINI PROJECT (IMPORTANT)
# 1.Bank Account System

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



# 2. Simple Quiz + Score System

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



# MINI PROJECT (REAL PYTHON USE)
# 3. Student Record Management System

# Uses: # file handling # OOP # exceptions # lists, dicts# functions

# Features:

# Add student

# View all students

# Save to file

# Load from file
import os

class Student:
       def __init__(self, student_id, name, age, marks):
              self.student_id = student_id
              self.name = name
              self.age = age
              self.marks = marks

       def to_string(self):
              return f"{self.student_id}, {self.name},{self.age},{self.marks}"
       
       @staticmethod
       def from_string(data_line):
              student_id, name, age, marks = data_line.strip().split(",")
              return Student(student_id, name, int(age), float(marks))
       

class StudentManager:
       def __init__(self, filename="students.txt"):
              self.filename = filename
              self.students = []
              self.load_from_file()

       def add_student(self):
              try:
                     student_id = input("Enter ID:")
                     name = input("Enter name:")
                     age = int(input("Enter age:"))
                     marks = float(input("Enter marks:"))


                     student = Student(student_id, name, age, marks)
                     self.students.append(student)
                     print("Student added successfully!\n")
              except ValueError:
                     print("❌ Invalid input. Age must be integer and marks must be number.\n")

       def view_student(self):
              if not self.students:
                     print("No students found.\n")     
                     return
              print("\n Student Records:") 
              print("-"* 40)   
              for s in self.students:
                     print(f"ID: {s.student_id} | Name: {s.name} | Age: {s.age} | Marks: {s.marks} ")  
                     print("-" * 40)


       def save_to_file(self):
              f = open(self.filename, "w") 
              for s in self.students:
                     f.write(s.to_string() + "\n" ) 
              print("Data saved to file!\n")

       
       def load_from_file(self):
              if not os.path.exists(self.filename):
                     return
              try:
                     f = open(self.filename, "r")
                     for line in f:
                            student = Student.from_string(line)
                            self.students.append(student)

              except Exception:
                     print("Error loading file.\n")


def main():
       manager = StudentManager()

       while True:
              print("\n====== Student Record System ======")
              print("1. Add Student")
              print("2. View All Students")
              print("3. Save to File")
              print("4. Exit")


              choice = input("Enter your choice:")

              if choice == "1":
                            manager.add_student()
              elif choice == "2":
                            manager.view_student()
              elif choice == "3":
                            manager.save_to_file()
              elif choice == "4":
                            print("Exiting.... Goodbye!")
                            break
              else:
                            print("Invalid choice. Try again.")


if __name__ == "__main__":
              main()








# BONUS MASTER CHALLENGE

# 4.Build a Contact Book App:

# Store contacts in file

# Use class Contact

# Add / Search / Delete contacts:

import os

class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def to_string(self):
        return f"{self.name},{self.phone},{self.email}"

    @staticmethod
    def from_string(line):
        name, phone, email = line.strip().split(",")
        return Contact(name, phone, email)


class ContactBook:
    def __init__(self, filename="contacts.txt"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def add_contact(self):
        try:
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")

            self.contacts.append(Contact(name, phone, email))
            print("✅ Contact added successfully!\n")
        except Exception:
            print("❌ Error adding contact.\n")

    def view_contacts(self):
        if not self.contacts:
            print("📭 No contacts found.\n")
            return

        print("\n📒 Contact List")
        print("-" * 40)
        for c in self.contacts:
            print(f"Name: {c.name} | Phone: {c.phone} | Email: {c.email}")
        print("-" * 40)

    def search_contact(self):
        keyword = input("Enter name to search: ").lower()
        found = False
        for c in self.contacts:
            if keyword in c.name.lower():
                print(f"🔎 Found → {c.name} | {c.phone} | {c.email}")
                found = True
        if not found:
            print("❌ No contact found.\n")

    def delete_contact(self):
        name = input("Enter name to delete: ").lower()
        for c in self.contacts:
            if c.name.lower() == name:
                self.contacts.remove(c)
                print("🗑 Contact deleted!\n")
                return
        print("❌ Contact not found.\n")

    def save_contacts(self):
        with open(self.filename, "w") as f:
            for c in self.contacts:
                f.write(c.to_string() + "\n")
        print("💾 Contacts saved!\n")

    def load_contacts(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r") as f:
            for line in f:
                self.contacts.append(Contact.from_string(line))


def main():
    book = ContactBook()

    while True:
        print("\n====== 📱 CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Save & Exit")

        choice = input("Choose option: ")

        if choice == "1":
            book.add_contact()
        elif choice == "2":
            book.view_contacts()
        elif choice == "3":
            book.search_contact()
        elif choice == "4":
            book.delete_contact()
        elif choice == "5":
            book.save_contacts()
            print("👋 Goodbye Rajani!")
            break
        else:
            print("❌ Invalid choice.")


if __name__ == "__main__":
    main()



# 5. Expense Tracker App

# Features:

# Add expense

# View all

# Save to file

# Load from file

# Total monthly expense

# Uses:
# ✔ OOP
# ✔ File handling
# ✔ Functions
# ✔ Exceptions
# ✔ Lists & dicts

import os

class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount

    def to_string(self):
        return f"{self.category},{self.amount}"

    @staticmethod
    def from_string(line):
        category, amount = line.strip().split(",")
        return Expense(category, float(amount))


class ExpenseTracker:
    def __init__(self, filename="expenses.txt"):
        self.filename = filename
        self.expenses = []
        self.load_from_file()

    def add_expense(self):
        try:
            category = input("Enter category (Food/Rent/Travel/etc): ")
            amount = float(input("Enter amount: "))
            self.expenses.append(Expense(category, amount))
            print("✅ Expense added.\n")
        except ValueError:
            print("❌ Amount must be a number.\n")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses found.\n")
            return

        print("\n--- All Expenses ---")
        for e in self.expenses:
            print(f"{e.category} → {e.amount}")
        print()

    def save_to_file(self):
        with open(self.filename, "w") as f:
            for e in self.expenses:
                f.write(e.to_string() + "\n")
        print("💾 Saved to file.\n")

    def load_from_file(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r") as f:
            for line in f:
                self.expenses.append(Expense.from_string(line))

    def total_monthly_expense(self):
        total = sum(e.amount for e in self.expenses)
        print(f"\n📊 Total Monthly Expense: {total}\n")


def main():
    tracker = ExpenseTracker()

    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Save to File")
        print("4. Show Total Monthly Expense")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.save_to_file()
        elif choice == "4":
            tracker.total_monthly_expense()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice.\n")


if __name__ == "__main__":
    main()





# 6.Build a Library Management System:

# Store books in file

# Add / Issue / Return books

# Use OOP + file handling
import os

class Book:
    def __init__(self, book_id, title, author, is_issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = is_issued

    def to_string(self):
        return f"{self.book_id},{self.title},{self.author},{self.is_issued}"

    @staticmethod
    def from_string(line):
        book_id, title, author, is_issued = line.strip().split(",")
        return Book(book_id, title, author, is_issued == "True")


class LibraryManager:
    def __init__(self, filename="library.txt"):
        self.filename = filename
        self.books = []
        self.load_books()

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        self.books.append(Book(book_id, title, author))
        print("✅ Book added!\n")

    def view_books(self):
        if not self.books:
            print("No books available.\n")
            return
        print("\n📚 Book List:")
        for b in self.books:
            status = "Issued" if b.is_issued else "Available"
            print(f"{b.book_id} | {b.title} | {b.author} | {status}")
        print()

    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")
        for b in self.books:
            if b.book_id == book_id:
                if b.is_issued:
                    print("❌ Book already issued.\n")
                else:
                    b.is_issued = True
                    print("📕 Book issued successfully!\n")
                return
        print("❌ Book not found.\n")

    def return_book(self):
        book_id = input("Enter Book ID to return: ")
        for b in self.books:
            if b.book_id == book_id:
                if not b.is_issued:
                    print("❌ Book is not issued.\n")
                else:
                    b.is_issued = False
                    print("📗 Book returned successfully!\n")
                return
        print("❌ Book not found.\n")

    def save_books(self):
        with open(self.filename, "w") as f:
            for b in self.books:
                f.write(b.to_string() + "\n")
        print("💾 Data saved to file!")


    def load_books(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r") as f:
            for line in f:
                self.books.append(Book.from_string(line))


def main():
    manager = LibraryManager()

    while True:
        print("\n===== 📚 Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Save & Exit")

        choice = input("Choose option: ")

        if choice == "1":
            manager.add_book()
        elif choice == "2":
            manager.view_books()
        elif choice == "3":
            manager.issue_book()
        elif choice == "4":
            manager.return_book()
        elif choice == "5":
            manager.save_books()
            print("👋 Goodbye Rajani!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()




# 7. To-Do List App (Console Version)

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