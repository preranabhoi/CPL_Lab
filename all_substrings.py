str_val = input("Enter a String: ")
n = len(str_val)

print("\nAll Possible Substrings:")

for i in range(n):
    for j in range(i + 1, n + 1):
        print(str_val[i:j])
