# Variables are containers for storing data values. In Python, variables do not need to be declared
# with any particular type, and can even change type after they have been set.
x = 10
print(bool(x))

#boolean variables can only have two values: True or False. They are often used in conditional
#statements and loops to control the flow of a program.
y = 10
if y < 10:
 print(y)
 
 #Loops are used to execute a block of code repeatedly until a certain condition is met.
 #In Python, there are two main types of loops: for loops and while loops.
 while y < 10:
    print(y)
    y += 1
    
for i in range(5):
    print(i)