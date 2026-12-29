import random
import time

best_time = None

print("Reaction Time Tester")
print("Wait for 'GO!' and press Enter as fast as you can.\n")

while True:
    choice = input("Press Enter to start (or type 'q' to quit): ").lower().strip()
    if choice == "q":
        if best_time is not None:
            print(f"\nYour fastest reaction time was: {best_time:.3f} seconds")
        print("Goodbye!")
        break

    print("Get ready...")
    wait_time = random.uniform(2, 5)
    time.sleep(wait_time)

    print("GO!")
    start = time.time()
    input()
    reaction = time.time() - start

    if reaction < 0.05:
        print("Too early! Wait for 'GO!' next time.\n")
    else:
        print(f"Your time: {reaction:.3f} seconds")
        if best_time is None or reaction < best_time:
            best_time = reaction
            print("New personal best!\n")
        else:
            print(f"Best so far: {best_time:.3f} seconds\n")
