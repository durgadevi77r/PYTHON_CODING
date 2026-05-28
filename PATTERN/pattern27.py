n=int(input())
k=0

for i in range(n):
    for j in range(n):
        if(i%2==0):
            k=k+1
            print(k,end=" ")
        else:
            print(k,end=" ")
            k=k-1
    k=k+n
    print()