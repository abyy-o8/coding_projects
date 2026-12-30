import random

score = 0
streak = 0

print("Quick Math Quiz!")
print("Solve the problems. Type 'q' to quit.\n")

while True:
    num1 = random.randint(1, 12)
    num2 = random.randint(1, 12)
    operator = random.choice(["+", "-", "*"])

    if operator == "+":
        answer = num1 + num2
    elif operator == "-":
        answer = num1 - num2
    else:
        answer = num1 * num2

    user_input = input(f"What is {num1} {operator} {num2}? ").strip()

    if user_input.lower() == "q":
        print(f"\nQuiz ended! Final score: {score}")
        break

    if not user_input.lstrip("-").isdigit():
        print("Please enter a valid number.\n")
        continue

    if int(user_input) == answer:
        score = score + 1
        streak = streak + 1
        print(f"Correct! Score: {score} | Streak: {streak}\n")
    else:
        streak = 0
        print(f"Wrong! The answer was {answer}. Streak reset.\n")
