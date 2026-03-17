arr = list(map(int, input("Enter array: ").split()))
arr.sort()
n=len(arr)
mid=n/2
print("sorted array",arr)
print("Median:",arr[mid])
print("Position of median:",mid)


