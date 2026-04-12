# File-Handling

# 1.Read the same file and print its content.
f = open("notes.txt", "r")
data = f.read()
print(data)
f.close()




# 2.Create a file students.txt and:

# write 5 student names

# read and print them

# append 2 more names

# step 1: write 5 student names
f = open("students.txt", "w")
f.write("Samarth\nAmar\nSamar\nKrishna\nRam\n")

# step 2: read and print them 
f = open("students.txt", "r")
print("Students in file:")
print(f.read())

#  step 3: append 2 more names
f = open("students.txt", "a")
f.write("Sita\nGita\n")

# read again to see final result
f = open("students.txt", "r")
print("Updated students List:")
print(f.read())


# 3.Create a file marks.txt:

# write student names + marks

# read file and print only students who passed


# step1: write student names with marks
f = open("marks.txt", "w")
f.write("Samarth 97\n")
f.write("Amar 35\n")
f.write("Samar 77\n")
f.write("Krishna 89\n")
f.write("Ram 78\n")

# step 2: read file and print only students who passed
print("Passed students:\n")

f = open("marks.txt", "r")
for line in f:
       name, mark = line.split()
       mark = int(mark)

       if mark >= 40:
              print(name, ":", mark)


# 4.Create expenses.txt:

# write daily expenses

# read and calculate total

f = open("expenses.txt", "w")
f.write("Rice 80\n")
f.write("Vegetables 100\n")
f.write("Salt 10\n")
f.write("Sugar 10\n")
f.write("Milk 110\n")
f.close()


f = open("expenses.txt", "r")

total = 0
for line in f:
    item, price = line.split()
    total += int(price)

f.close()   
print("Total Expenses:", total)


# 5.Create users.txt:

# save username & password

# read and validate login

# step 1: save username and password
f = open("users.txt", "w")
f.write("razzneekc@gmail.com, rajanikc123456\n")
f.close()


# Step 2: Take login input
username = input("enter username:")
password = input("Enter password:")

# Step 3: Read and validate
f = open("users.txt", "r")
found = False

for line in f:
    saved_user, saved_pass = line.strip().split(",")

    if username == saved_user and password == saved_pass:
        found = True
        break

f.close()

# step 4: result

if found:
    print("Login successful")

else:
    print("Invalid username or password")


# 6.Create todo.txt:

# add tasks

# show all tasks

# delete a task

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



# 7.Create scores.txt:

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



# 8.Create contacts.txt:

# add contacts (name, phone)

# search by name

# delete a contact

import os

filename = "contacts.txt"

def add_contact():
    name = input("Enter name:")
    phone = input("Enter phone:")
    
    with open(filename, "a") as f:
        f.write(name + "," + phone + "\n")

    print("Contact added successfully!\n")


#  search contact
def search_contact():
    name_to_search = input("Enter name to search:")
    found = False

    if not os.path.exists(filename):
        print("No contacts found.\n")
        return
    
    with open(filename, "r") as f:
        for line in f:
            name, phone = line.strip().split(",")
            if name.lower() == name_to_search.lower():
                print(f"Found: {name} - {phone}\n")
                found = True
                break

    if not found:
        print("Contact not found.\n")


# Delete Contact
def delete_contact():
    name_to_delete = input("Enter name to delete: ")
    lines = []

    if not os.path.exists(filename):
        print("No contacts to delete.\n")
        return

    with open(filename, "r") as f:
        lines = f.readlines()

    with open(filename, "w") as f:
        for line in lines:
            name, phone = line.strip().split(",")
            if name.lower() != name_to_delete.lower():
                f.write(line)

    print("Contact deleted if it existed.\n")


# Menu
while True:
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.\n")      


# 9.Create expenses.txt:

# write daily expenses

# read and calculate total and average  

# Write daily expenses
with open("expenses.txt", "w") as f:
    f.write("Food 8000\n")
    f.write("Health 3000\n")
    f.write("Education 10000\n")
    f.write("Other 10000\n")

# Read and calculate total & average
total = 0
count = 0

with open("expenses.txt", "r") as f:
    for line in f:
        category, amount = line.split()
        amount = int(amount)

        total += amount
        count += 1

average = total / count

print("Total expenses:", total)
print("Average expenses:", average)



# 10. Write a program that:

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
    for char in content: 
        if char not in punctuation:
            count_chars += 1

    print("Number of lines:", coutn_lines)
    print("Number of words:", count_words)
    print("Number of characters:", count_chars)

finally:
    f.close()
