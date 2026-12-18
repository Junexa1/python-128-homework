import random

secret_number = random.randint(1, 100)
tries = 0

while True:
    try:
        guess = int(input("Guess a number from 1 to 100: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    tries += 1

    if guess < secret_number:
        print("too low")
    elif guess > secret_number:
        print("too high")
    else:
        print("correct")
        print("Total tries:", tries)
        break
