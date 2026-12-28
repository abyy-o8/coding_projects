import random

words = [
    "python",
    "keyboard",
    "terminal",
    "coffee",
    "galaxy",
    "puzzle",
    "coding",
    "rocket",
    "winter",
    "guitar"
]

score = 0

print("Word Scramble Game!")
print("Unscramble the word. Type 'skip' to pass or 'q' to quit.\n")

while True:
    word = random.choice(words)
    letters = list(word)
    random.shuffle(letters)
    scrambled = "".join(letters)

    print(f"Scrambled word: {scrambled}")
    guess = input("Your guess: ").lower().strip()

    if guess == "q":
        print(f"\nGame over! Final score: {score}")
        break
    elif guess == "skip":
        print(f"Skipped! The word was: {word}\n")
    elif guess == word:
        score = score + 1
        print(f"Correct! Score: {score}\n")
    else:
        print(f"Nope! The word was: {word}\n")
