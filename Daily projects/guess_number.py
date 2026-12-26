import random

secret_number = random.randint(1, 20)
tries = 0

print("Guess the Number!")
print("I am thinking of a number between 1 and 20.\n")

while True:
    guess = int(input("Your guess: "))
    tries = tries + 1

    if guess < secret_number:
        print("Too low! Try again.\n")
    elif guess > secret_number:
        print("Too high! Try again.\n")
    else:
        print(f"Nice! You got it in {tries} tries.")
        break
