n=int(input("Enter a no."))
iterations=0
max_iterations=1000
while True:
    rev=int(str(n)[::-1])
    n=n+rev
    iterations+=1
    if str(n)==str(n)[::-1]:
        print("Palindrome",n)
        print("iterations:",iterations)
        break
    if iterations>max_iterations:
        print("No palindrome found in limit")
        break