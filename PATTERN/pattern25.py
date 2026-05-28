n=int(input())
mid=(n//2)+1
for i in range(1,n+1):
    for j in range(n):
        if(i==mid):
            print("*",end="")
        elif(j==mid-1):
            print("*",end=" ")
        else:
            print(" ",end="")
    print()