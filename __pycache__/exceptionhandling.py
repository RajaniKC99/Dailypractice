# 1.Create your own module with:

# one math function

# one string function
# and import it into another file.

# main.py
# main.py
import mymodule

num = 5
print("Square:", mymodule.square(num))      # Square: 25

word = "Python"
print("Reversed:", mymodule.reverse_string(word))  # Reversed: nohtyP


# SECTION 6: Exception Handling

# 2.Write a program that:

# handles division by zero

# handles invalid input
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

except ValueError:
    print("Error: Please enter valid numbers only.")

except Exception as e:
    print("Something went wrong:", e)

else:
    print("Calculation successful ✅")

finally:
    print("Program finished.")


# 3.Write a program that safely:

# takes number input

# handles invalid input

# handles division by zero

try:
    num1 = int(input("Enter a first number:"))
    num2 = int(input("Enter a second number:"))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide by zero." )

except ValueError:
    print("Error: Please enter valid number only.")

except Exception as e:
    print("Something went worng:", e)

else:
    print("Calculation successful!")

finally:
    print("Program finished.")



# 4.Write a program that:

# takes integer input safely

# handles invalid input

# handles negative numbers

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



# 5.Take input of two numbers and divide:

# Handle division by zero

# Handle invalid input

try:
    num1 = int(input("Enter a first number:"))
    num2 = int(input("Enter a second number:"))


    result = num1 / num2 
    print("Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

except ValueError:
    print("Error: Please enter valid number only.")

except Exception as e:
    print("Something went worng:", e)

else:
    print("Calculation successful!")

finally:
    print("Program finished.")




# 6.Open a file safely:
# If file doesn’t exist, create it
    

filename = "data.txt"

try:
    with open(filename, "a") as file:
        file.write("File opened successfully.\n")
    print("File is ready.")

except Exception as e:
    print("Error:", e)




# 7. Ask the user to enter a number between 1–10:

# Raise a custom exception OutOfRangeError if it's outside 1–10
# Handle ValueError if they type a word instead of number
# Use finally to print "Input process complete"


# Step 1 — Define custom exception first
class OutOfRangeError(Exception):
    pass
# Step 2 — Use try/except/finally
try:
    user = int(input("Enter a number between 1-10:"))

    if user < 1 or user > 10:
         raise OutOfRangeError("Number is out of range!")


except ValueError:
    print("Error: Please a valid number instead of word.")

except OutOfRangeError as e:
    print(f"Error: {e}")

finally:
    print("Input process complete.")



# 8. Open a file that does not exist and handle the error gracefully using try/except/else/finally

try:
    f = open("demofile.txt", "r")
except FileNotFoundError:
    print("Error: File not found!")
else:
    content = f.read()
    print("File content:", content)
    f.close()
finally:
    print("File process complete.")