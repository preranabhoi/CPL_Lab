n = int(input("Enter number of jobs: "))
order = []

for i in range(n):
    day = int(input("Enter days: "))
    fine = int(input("Enter fine: "))
    pri = fine / day
    order.append([i + 1, pri])   

for i in range(n):
    for j in range(i + 1, n):
        if order[i][1] < order[j][1]:
            order[i], order[j] = order[j], order[i]  

print("Job order:")
for i in order:
    print(i[0], end=" ")
