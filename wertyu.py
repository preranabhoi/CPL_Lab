keyboard = ['`','1','2','3','4','5','6','7','8','9','0','-','=',
            'Q','W','E','R','T','Y','U','I','O','P','[',']','\\',
            'A','S','D','F','G','H','J','K','L',';','\'',
            'Z','X','C','V','B','N','M',',','.','/']

text = input("Enter the typed text: ")

input_arr = list(text)

result = ""

for ch in input_arr:
    if ch == " ":
        result += " "
    else:
        for i in range(len(keyboard)):
            if keyboard[i] == ch:
                result += keyboard[i-1]
                break

print("Corrected text:", result)
