n = int(input("Enter N: "))

max_hops = 0

for i in range(1, n + 1):

    temp = i
    count = 0

    while temp != 1:

        if temp % 2 == 0:
            temp //= 2
        else:
            temp = 3 * temp + 1

        count += 1

    print(i, "->", count)

    if count > max_hops:
        max_hops = count

print("Maximum hops:", max_hops)