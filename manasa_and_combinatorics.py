MOD = 10**9 + 7

# Function to calculate factorial with modulo
def factorial(n):

    fact = 1

    for i in range(1, n + 1):
        fact = (fact * i) % MOD

    return fact


# Function to calculate nCr
def nCr(n, r):

    if r > n:
        return 0

    num = factorial(n)

    den = (factorial(r) * factorial(n - r)) % MOD

    return (num * pow(den, MOD - 2, MOD)) % MOD


# Input
n = int(input("Enter n: "))
r = int(input("Enter r: "))

# Output
print("nCr =", nCr(n, r))