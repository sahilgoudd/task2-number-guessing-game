import random

print("🎮 Number Guessing Game")
print("Guess a number between 1 and 100")

secret_number = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > secret_number:
        print("Too High!")

    elif guess < secret_number:
        print("Too Low!")

    else:
        print("🎉 Correct!")
        print("Number was:", secret_number)
        print("Attempts taken:", attempts)
        break
