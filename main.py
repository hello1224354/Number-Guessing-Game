import random

print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.\nAnd you have to guess the correct number!")

secret_number = random.randint(1, 100)

print("""
Please select difficulty:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)
""")

chances = int(input("Enter your choice: "))
if (chances == 1):
    chances = 10
elif (chances == 2):
    chances = 5
else:
    chances = 3

guess = 0
while (chances > 0):
    chances -= 1
    guess += 1
    guess_number = int(input("Enter your guess: "))
    if (guess_number > secret_number):
        print(f"The number is less than {guess_number}.")
    elif (guess_number < secret_number):
        print(f"The number is greater than {guess_number}.")
    else:
        print(f"Congratulations! You guessed the correct number in {guess} attempts.")