import time

responses = [
    "Turning it back off...",
    "Please stop.",
    "Seriously, there is nothing here.",
    "I have other things to do. (I don't, I'm a Python script.)",
    "Are you really doing this again?",
    "Fine. I'm going to take my time now.",
    "...",
    "You win. I'm leaving."
]

def useless_box():
    attempts = 0
    print("=== THE USELESS BOX ===")
    print("Current state: [ OFF ]")

    while attempts < len(responses):
        user_input = input("\nPress ENTER to flip the switch ON (or type 'q' to quit): ")
        if user_input.lower() == 'q':
            print("Smart choice. Goodbye.")
            return

        print("Switch flipped: [ ON ]")

        # Pause gets dramatically longer on the 6th attempt
        delay = 3.0 if attempts == 5 else 0.8
        time.sleep(delay)

        print(f"Box: {responses[attempts]}")
        time.sleep(0.6)
        print("Switch flipped: [ OFF ]")
        attempts += 1

    print("\n*The box locks itself from the inside and refuses to run anymore.*")

if __name__ == "__main__":
    useless_box()
