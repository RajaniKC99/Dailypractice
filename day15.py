#  Day 15 – Full Python Master Practice (ALL Chapters)

"""
#  SECTION 1: Basics & Conditions
# 1. Take a 3-digit number from the user and:
# Print each digit separately
# Print the sum of digits
# Print the reverse of the number
# (Do not use string slicing or built-in reverse)

num = int(input("Enter a 3-digit number:"))

digit1 = num // 100
digit2 = (num // 10) % 10
digit3 = num % 10

print("Digits")  
print(digit1)
print(digit2)
print(digit3)

sum_digit = digit1 + digit2 + digit3
print("Sum of digits:", sum_digit)

# reverse 
reversed = digit3 * 100 + digit2 *  10 + digit1
print("Reverse of the number:", reversed)


# 2. A shop gives discount based on purchase amount:
# Below 500 → No discount
# 500–999 → 5% discount
# 1000–4999 → 10% discount
# 5000 and above → 20% discount
# Take the purchase amount and print the discount amount and final price
amount = int(input("Enter a purchase amount:"))

if amount < 500:
    discount = 0
elif amount <= 999:
    discount = amount * 0.05
elif amount <= 4999:
    discount = amount * 0.10
else:
    discount = amount * 0.20
    
    

final_price = amount - discount

print(f"Original price: Rs.{amount}")
print(f"Discount amount: Rs.{discount}")
print(f"Final price: Rs.{final_price}")

"""

# SECTION 2: Loops & Logic
# 3. Print this pattern using loops:
# *****
# ****
# ***
# **
# *

for i in range(6, 0, -1):
  print("*"* i)


# Then print this diamond pattern:
#   *
#  ***
# *****
#  ***
#   *

for i in range(1, 6, 2):
  spaces = " " * ((5 - i) // 2)
  print(spaces + "*"* i)


for i in range(3, 0, -2):
    spaces = " " * ((5 - i) // 2)
    print(spaces +"*" * i)

"""
#4.Take a number from the user and print its multiplication table from 1 to 20 — but:
# Print "Buzz" instead of the result if it is divisible by 3
# Print "Fizz" instead if divisible by 5
# Print "BuzzFizz" if divisible by both 

num = int(input("Enter a number:"))

#  multiplication
for i in range(1, 21):
   result = num * i

   

   if result % 3 == 0 and result % 5 == 0:
       print(f"{num} x {i} = BuzzFizz")
   elif result % 3 == 0:
       print(f"{num} x {i} = Buzz")
   elif result % 5 == 0:
       print(f"{num} x {i} =Fizz")
   else:
      print(f"{num} x {i} = {result}")


# 5. Find all Prime numbers between two numbers entered by the user
# Count how many primes were found
# Print the sum of all those primes

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))


count_prime = 0
total = 0
primes = []

for num in range(num1, num2 + 1):
   if num < 2:
      continue
   
   is_prime = True
   for i in range(2, num):
      if num % i == 0:
         is_prime = False
         break
    
   if is_prime:
      primes.append(num)
      count_prime += 1
      total += num


print("Prime numbers:", primes)
print("Count of primes:", count_prime)
print("Sum of primes:", total)
"""
"""
#  SECTION 3:Functions & Strings
# 6. Write a function analyze_password(password) that checks:
# At least 8 characters long
# Contains at least one uppercase letter
# Contains at least one lowercase letter
# Contains at least one digit
# Contains at least one special character (!@#$%)
# Print "Strong", "Medium", or "Weak" based on how many conditions pass

def analyze_password(password):
   special_char = "!@#$%"
   score = 0
   # Check each condition and add to score
   if len(password) >= 8:
      score += 1

   has_upper = False 
   for ch in password:
         if ch.isupper():
            has_upper = True
   if has_upper:
      score += 1

   has_lower = False
   for ch in password:
      if ch.islower():
         has_lower = True
   if has_lower:
      score += 1
   

   has_digit = False 
   for ch in password:
        if ch.isdigit():
            has_digit = True
   if has_digit:
        score += 1


   has_special = False
   for ch in password:
      if ch in special_char:
         has_special = True
   if has_special:
      score += 1

#    rate based on score

   if score == 5:
      print("Strong")
   elif score >= 3:
      print("Medium")
   else:
      print("Weak")

   print(f"Score: {score}/5")

password = input("Enter password:")
analyze_password(password)
"""


# 7. Write a function word_wrap(sentence, width) that:
# Breaks a long sentence into lines where no line exceeds the given width
# Does not break words in the middle
# Example: word_wrap("I love Python programming", 10) →
sentence = "Noodles are a popular food enjoyed in many countries around the world."
def word_wrap(sentence, width):
   words = sentence.split()
   current_line = ""
   for word in words:
      if current_line == "":
         current_line = word
      elif len(current_line) + 1 + len(word) <= width:
         current_line += " " + word
      else:
         print(current_line)
         current_line = word
   
   if current_line:
      print(current_line)

# call the function
word_wrap(sentence, 15)
   
# 8. Write a function that takes a sentence and:
# Removes all duplicate words (keep first occurrence)
# Returns the sentence with words in alphabetical order
# Counts the total unique words
sentence = "Noodles are a popular. food enjoyed ,,in many ?countries around the world."

def process_sentence(sentence):
   unique = []
   words = sentence.split()

   for word in words:
      word = word.strip(".,!?")
      word = word.lower()
      if word not in unique:
         unique.append(word)
   
         
      sorted_words = sorted(unique)
      result = " ".join(sorted_words)
      count = len(unique)
      return result, count

# call the function
result, count = process_sentence(sentence)
print("Unique words alphabetically:", result)
print("Total unique words:", count)
