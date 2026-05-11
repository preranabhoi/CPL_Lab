print("Enter number of test cases:")

t = int(input())

for i in range(t):

    print("Enter burger price, soda price and combo price:")

    b, s, c = map(int, input().split())

    profit = (b + s) - c

    print("Profit is:", profit)