#Number guessing game


import random


number = random.randint(1, 100)
guess = None

while guess != number:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("Correct!")
        

#FizzBuzz game
number = random.randint(1, 100)
for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print(f"{number} is buzz")
    elif number % 3 == 0:
        print(f"{number} is fizz")
    elif number % 5 == 0:
        print(f"{number} is fizzbuzz")
    else:
        print(number)
        
#multiplication table
number = int(input("Enter a number to generate its multiplication table: "))
for i in range(1, 11):
    result = number * i
    print(f"{number} x {i} = {result}")
    