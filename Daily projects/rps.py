import random

choices = ["rock", "paper", "scissors"]
your_score = 0
computer_score = 0

print("Rock, Paper, Scissors!")
print("Type rock, paper, or scissors. Type 'q' to quit.\n")

while True:
    player = input("Your choice: ").lower().strip()

    if player == "q":
        print(f"\nFinal Score -> You: {your_score} | Computer: {computer_score}")
        break

    if player not in choices:
        print("Invalid choice. Try rock, paper, or scissors.\n")
        continue

    computer = random.choice(choices)
    print(f"Computer chose: {computer}")

    if player == computer:
        print("It's a tie!\n")
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You win this round!\n")
        your_score = your_score + 1
    else:
        print("Computer wins this round!\n")
        computer_score = computer_score + 1
