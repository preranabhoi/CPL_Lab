def sockMerchant(socks):
    count = {}
    pairs = 0

    for sock in socks:
        if sock in count:
            count[sock] += 1
        else:
            count[sock] = 1

    for color in count:
        pairs += count[color] // 2

    return pairs


# User input
n = int(input("Enter number of socks: "))
socks = list(map(int, input("Enter sock colors separated by space: ").split()))

# Calculate pairs
result = sockMerchant(socks)

print("Total matching pairs of socks:", result)
