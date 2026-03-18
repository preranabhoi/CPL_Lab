arr = list(map(int, input("Enter array: ").split()))
arr.sort()

n = len(arr)

if n % 2 == 1:
    mid = n // 2
    median = arr[mid]
else:
    mid1 = n // 2 - 1
    mid2 = n // 2
    median = (arr[mid1] + arr[mid2]) / 2

print("Sorted array:", arr)
print("Median:", median)