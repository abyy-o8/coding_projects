import random

print("Secret Santa Picker")
print("Type each name and press Enter. Type 'done' when finished.\n")

names = []

while True:
    name = input("Name: ").strip()
    if name.lower() == "done":
        break
    if name != "":
        names.append(name)

if len(names) < 2:
    print("\nYou need at least 2 people for Secret Santa!")
else:
    random.shuffle(names)
    print("\nHere are the pairings:")

    for i in range(len(names)):
        giver = names[i]
        if i == len(names) - 1:
            receiver = names[0]
        else:
            receiver = names[i + 1]
        print(giver, "-->", receiver)
