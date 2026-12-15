#Funtions in python are defined using the def keyword. Functions can take arguments,
# which are values passed to the function when it is called. These arguments can be used
# within the function to perform operations or calculations.


def my_function():
    print("Hello World")
my_function()  # Calling the function to execute it

#Scope refers to the region of the code where a variable is defined and can be accessed.
# In Python, there are two main types of scope: local and global.

x = 10  # Global variable
def my_function():
    y = 5  # Local variable
    print("Inside the function, x =", x)  # Accessing global variable
    print("Inside the function, y =", y)  # Accessing local variable

my_function()  # Calling the function to execute it

#Arguments can be passed to functions in Python. T
# hese arguments can be of any data type, including numbers, strings, lists, and even other functions.

def my_function_with_args(a, b):
    return a + b  # Returning the sum of the two arguments
result = my_function_with_args(5, 10)  # Calling the function with arguments
print("The result of the function is:", result)  # Printing the result