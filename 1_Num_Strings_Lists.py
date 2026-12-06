# There are three types of Numbers in Python:1. Integers (int): Whole numbers without a decimal point, e.g., -3,
#     0, 42. They can be positive or negative and can be of arbitrary size.
# 2. Floating-point numbers (float): Numbers with a decimal point, e.g., -3.14, 0.0, 2.71828. They can also be expressed in scientific notation, e.g., 1.5e2 (which is 150.0).
# 3. Complex numbers (complex): Numbers with a real and an imaginary part, e.g., 2 + 3j, where 'j' represents the imaginary unit. Complex numbers are used in advanced mathematical computations.

import random


print("Integer examples: 9")
print("Float number examples: 0.9")
print("Complex number examples: 9j")

a = 9
print(float(a))
b = 0.9
print(int(b))
c= 9j
print(complex(c))
print(random.randint(1, 100))
# Strings in Python are sequences of characters enclosed in either single quotes (' '), double quotes (" "), or triple quotes (''' ''' or """ """). They can contain letters, numbers, symbols, and whitespace. Strings are immutable, meaning they cannot be changed after they are created. 

x = "Double quotes"
y = 'Single quotes'
print(f"string examples are: {x} and {y}")
print(f"String slicing x = {x[2:5]}")
print(f"From end {y[2:]}")
print(f"From start {y[:5]}")
print(x.upper())
print(y.lower())
print(x.replace("Double", "Single"))
print(x+" "+y)

# Lists in Python are ordered collections of items that can hold a variety of data types, including numbers, strings, and even other lists. Lists are defined using square brackets [ ] and can be modified after creation (they are mutable). You can add, remove, or change elements in a list.

my_list = [1, 2, 3, "Hello", "World"]
my_list2 = [1, 2, 3, 4, "Hello", "World"]
print(f"List examples are: {my_list}")
my_list.append("Python")
print(f"Updated list: {my_list}")
my_list.remove(3)
print(my_list)
my_list.clear()
print(my_list)
my_list.copy()
print(my_list)
my_list2.insert(2, "Inserted")
print(my_list2)
my_list2.pop(5)
print(my_list2)
my_list2.reverse()
print(my_list2)
my_list2.sort()
print(my_list2)