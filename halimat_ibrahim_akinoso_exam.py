# QUESTION 1

# Write a Python program that works as a basic calculator with continuous use

import math

def add(a, b):
    return(a + b)

def subtract (a, b):
  return a - b

def multiply (a, b):
  return a * b

def divide (a, b):
  if b != 0:
    return a / b
  else:
    return "Error: Division by Zero"

print("Choose Operation:  +, -, *. / or exit to quit")
while True:
    choice = input("Enter choice (+/-/*///exit): ")
  # Get two numbers as input from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
  
if choice == '+':
    print("Result:", add (num1, num2))
elif choice == '-':
    print("Result:", subtract(num1, num2))
elif choice == '*':
    print("Result:", multiply(num1, num2)) 
elif choice == '/':
    print("Result:", divide(num1, num2))
elif choice == 'exit':
   print("Exiting the Calculator . Good bye")
else:
    print("Invalid choice")  


# QUESTION 2
#Complete the missing parts of the program below so that it keeps asking the user for a number and tells whether it is even or odd.

while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit":
        print("Goodbye!")
        break    # break out of loop
    
    num = int(user_input)   # convert to integer
    
    if num % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")
        
        
        
        
 # QUESTION 3
 #The following code is supposed to ask for a user’s age repeatedly and say whether they are allowed to vote (18+).It should also exit if the user types 'exit'. However, the code contains errors.
 
 
while True:
    age = input("Enter your age (or type exit to quit): ")
    if age == "exit":
        print("Goodbye!")
        break
    
    try:
        if age >= 18:
            print("You can vote")
        else:
            print("You cannot vote")
    except ValueError:
        print("Invalid input")