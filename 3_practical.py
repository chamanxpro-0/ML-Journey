# 10 practical examples of functions in Python

# Example 1: A simple function that prints a message
def print_message():
    print("Hello, World!")
print_message()  # Calling the function to execute it

# Example 2: A function that takes an argument and prints it
def print_value(value):
    print(value)
print_value("This is a test message.")  # Calling the function with an argument

# Example 3: A function that takes two arguments and returns their sum
def add_numbers(a, b):
    return a + b
result = add_numbers(5, 10)  # Calling the function with arguments

# Example 4: A function that calculates the area of a rectangle
def calculate_area(length, width):
    return length * width
area = calculate_area(5, 10)  # Calling the function with arguments
print("The area of the rectangle is:", area)

# Example 5: A function that checks if a number is even
def is_even(number):
    return number % 2 == 0
print(is_even(5))  # Calling the function with an argument

# Example 6: A function that takes a list and returns the maximum value
def find_max(numbers):
    return max(numbers)
print("The maximum value is:", find_max([1, 2, 3, 4, 5]))

# Example 7: A function that takes a string and returns it in uppercase
def convert_to_uppercase(text):
    return text.upper()
print(convert_to_uppercase("Hello, World!"))

# Example 8: A function that takes a list and returns a new list with only even numbers
def filter_even_numbers(numbers):
    return [n for n in numbers if n % 2 == 0]
print("The even numbers are:", filter_even_numbers([1, 2, 3, 4, 5]))
# Example 9: A function that takes a dictionary and prints all key-value pairs
def print_dict_items(dictionary):
    for key, value in dictionary.items():
        print(f"{key}: {value}")

# Example 10: A recursive function to calculate the factorial of a number
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
    
#Leap example of calling the factorial function
print("The factorial of 5 is:", factorial(5))  # Calling the function with

#Two fer example
def two_fer(name="you"):
    return f"One for {name}, one for me."

print(two_fer())  # Calling the function with the default argument
print(two_fer("Alice"))  # Calling the function with a custom argument

#Raindrop example
def raindrops(number):
    result = ""
    if number % 3 == 0:
        result += "Pling"
    if number % 5 == 0:
        result += "Plang"
    if number % 7 == 0:
        result += "Plong"
    return result if result else str(number)
raindrop_result = raindrops(28)  # Calling the function with an argument
print("Raindrop result for 28 is:", raindrop_result)
