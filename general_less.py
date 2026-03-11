"""
Python Introduction Exercises
For absolute beginners (kids)

Run this file and follow the instructions printed on the screen.
"""

print("Welcome to Python! 🐍")
print("---------------------")
input("Press ENTER to start the first exercise...")

print("\nEXERCISE 1: PRINTING")
print("--------------------")

print("Hello!")
print("My name is Python.")
print("Programming is fun!")

print("\nTry editing the text in these print() lines!")
input("Press ENTER to continue...")


print("\nEXERCISE 2: TALKING WITH THE USER")
print("---------------------------------")

name = input("What is your name? ")
print("Nice to meet you,", name)

color = input("What is your favorite color? ")
print(name, "likes the color", color)

print("\nTry adding more questions!")
input("Press ENTER to continue...")


# -------------------------------------------------
# EXERCISE 3 — SIMPLE CALCULATOR
# -------------------------------------------------

print("\nEXERCISE 3: CALCULATOR")
print("----------------------")

number_a = input("Enter a number: ")
number_b = input("Enter another number: ")

result = number_a + number_b

print("The answer is:", result)

print("\nTry changing + to -, *, or /")
input("Press ENTER to continue...")


# -------------------------------------------------
# EXERCISE 4 — GUESS THE NUMBER GAME
# -------------------------------------------------

print("\nEXERCISE 4: GUESS THE NUMBER")
print("----------------------------")

secret = 7

guess = input("Guess the number between 1 and 10: ")

if guess == secret:
    print("You win!")
elif guess > secret:
    print("Too high!")
else:
    print("Too low!")

input("Press ENTER to continue...")


# -------------------------------------------------
# EXERCISE 5 — LOOPS
# -------------------------------------------------

print("\nEXERCISE 5: LOOPS")
print("-----------------")

print("Counting from 1 to 10:")

for i in range(1, 11):
    print(i)

print("\nTry changing the numbers in range()")
input("Press ENTER to continue...")


# -------------------------------------------------
# EXERCISE 6 — FUNCTIONS
# -------------------------------------------------

print("\nEXERCISE 6: FUNCTIONS")
print("---------------------")


def robot():
    print("Hello!")
    print("My name is Robo.")
    print("Goodbye!")


robot()

print("\nTry changing what the robot says!")
input("Press ENTER to continue...")


# -------------------------------------------------
# EXERCISE 7 — MAD LIBS GAME
# -------------------------------------------------

print("\nEXERCISE 7: MAD LIBS GAME")
print("-------------------------")

name = input("Enter a name: ")
animal = input("Enter an animal: ")
place = input("Enter a place: ")

print(name, "went to", place, "and saw a", animal)

input("Press ENTER to continue...")


# -------------------------------------------------
# EXERCISE 8 — DRAWING WITH LOOPS
# -------------------------------------------------

print("\nEXERCISE 8: DRAWING SHAPES")
print("--------------------------")

for i in range(1, 6):
    print("*" * i)

print("\nCan you make a bigger triangle?")
print("Try changing the numbers!")

print("\nGreat job! 🎉")
print("You just learned some Python basics.")
