# # Defining a function
# def greet(person):
#     print("Hello," + person + "!")

# # Calling the function
# greet("Alice")
# greet("Bob")
# greet("Ice")

# Basic calculator Program

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation4")

if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    result = num1 / num2
else: 
    result = "Enter Valid Operation"

print("Result:", result)


    