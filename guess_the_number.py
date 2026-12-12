# Guess the Number Game

import random

print("===== GUESS THE NUMBER GAME =====")

# Generate random number
secret_number = random.randint(1, 100)

attempts = 0

while True:

    guess = int(input("Guess a number (1-100): "))

    attempts += 1

    if guess > secret_number:
        print("Too high! Try again.")

    elif guess < secret_number:
        print("Too low! Try again.")

    else:
        print("Congratulations! You guessed correctly!")
        print("Number of attempts:", attempts)
        break
