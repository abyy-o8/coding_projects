import os
import time

# Start position (number of spaces from the left)
spaces = 0

while spaces < 30:
    # Clear the terminal screen
    os.system("cls")  # (Change "cls" to "clear" if on Mac/Linux)

    # Print spaces to push the star right, then draw the star
    print(" " * spaces + "    *    ")
    print(" " * spaces + "  *****  ")
    print(" " * spaces + "*********")
    print(" " * spaces + "  *****  ")
    print(" " * spaces + "    *    ")

    # Move 1 space to the right
    spaces = spaces + 1

    # Wait 0.1 seconds before drawing the next frame
    time.sleep(0.1) 