text = input("Enter a sentence: ")

text = text.lower()

alphabet = "abcdefghijklmnopqrstuvwxyz"

is_pangram = True

for letter in alphabet:
    if letter not in text:
        is_pangram = False
        break

if is_pangram:
    print("The sentence is a Pangram")
else:
    print("The sentence is NOT a Pangram")
