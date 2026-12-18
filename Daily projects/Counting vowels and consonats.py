
preferred_sentence=input("Enter a sentence you like : ")

vowels={"a","e","i","o","u"}

vowels_count=0
consonants_count=0

for char in preferred_sentence.lower():

    if char.isalpha():

        if char in vowels:

            vowels_count+=1

        else:
            consonants_count+=1

print(f"Vowels : {vowels_count},  Consonants : {consonants_count}")
        









