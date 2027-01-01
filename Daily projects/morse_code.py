morse_code = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..",
    "E": ".", "F": "..-.", "G": "--.", "H": "....",
    "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.",
    "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.",
    " ": "/"
}

print("Morse Code Translator")
print("Type a message to translate (or 'q' to quit).\n")

while True:
    text = input("Your message: ").upper().strip()

    if text == "Q":
        print("Goodbye!")
        break

    result = []
    for char in text:
        if char in morse_code:
            result.append(morse_code[char])
        else:
            result.append("?")

    print("Morse:", " ".join(result), "\n")
