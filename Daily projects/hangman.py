import random

words = {
    "python": "Technology",
    "planet": "Space",
    "guitar": "Music",
    "island": "Geography",
    "rocket": "Space",
    "window": "Around the house",
    "forest": "Nature",
    "silver": "Materials",
    "coffee": "Food & Drink",
    "puzzle": "Games"
}

secret_word = random.choice(list(words.keys()))
hint = words[secret_word]
guessed_letters = []
lives = 6

print("Hangman Game!")
print("Guess the word one letter at a time.")
print("Type 'hint' anytime for the category.\n")

while lives > 0:
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display = display + letter + " "
        else:
            display = display + "_ "

    print("Word:", display)
    print(f"Lives left: {lives}")

    if "_" not in display:
        print("\nYou won! You guessed the word!")
        break

    guess = input("Guess a letter (or type 'hint'): ").lower().strip()

    if guess == "hint":
        print(f"Category: {hint}\n")
        continue

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess!\n")
    else:
        lives = lives - 1
        print("Wrong letter!\n")

if lives == 0:
    print(f"Game over! The word was: {secret_word}")
