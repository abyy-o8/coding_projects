import random

current = random.randint(1, 13)
streak = 0
best_streak = 0

print("Higher or Lower!")
print("Guess if the next number (1-13) will be higher or lower.")
print("Type 'h' for higher, 'l' for lower, or 'q' to quit.\n")

while True:
    print(f"Current number: {current}")
    guess = input("Higher or lower? (h/l): ").lower().strip()

    if guess == "q":
        print(f"\nGame over! Best streak: {best_streak}")
        break

    if guess not in ["h", "l"]:
        print("Please type 'h', 'l', or 'q'.\n")
        continue

    next_num = random.randint(1, 13)
    print(f"Next number: {next_num}")

    if next_num == current:
        print("Same number! Streak stays alive.\n")
    elif (guess == "h" and next_num > current) or (guess == "l" and next_num < current):
        streak = streak + 1
        if streak > best_streak:
            best_streak = streak
        print(f"Correct! Streak: {streak}\n")
    else:
        print(f"Wrong! Streak reset (Best: {best_streak}).\n")
        streak = 0

    current = next_num
