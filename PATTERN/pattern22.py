num=int(input())
for i in range(1,num+1):
    for j in range(1,num+1):
        if(i%2!=0 and j==num):
            print(i+1,end=" ")
        elif(i%2==0 and j==1):
            print(i+1,end=" ")
        else:
            print(i,end=" ")
    print()