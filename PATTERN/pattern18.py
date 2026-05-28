n = int(input())
k=0

for i in range(1,n+1):
    for j in range(i):
        k=k+1
        print(k,end=" ")
    print()