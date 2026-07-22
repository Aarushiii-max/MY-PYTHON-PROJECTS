import random

number = random.randint(1, 100)
tries = 0

guess = int(input("Guess a number between 1 and 100: "))
tries = tries + 1

while guess != number:

    if guess < number:
        print("Too low! Try again.")

    else:
        print("Too high! Try again.")

    guess = int(input("Enter your guess: "))
    tries = tries + 1

print("🎉 Congratulations! You guessed the correct number!")
print("You guessed the number in", tries, "tries.")