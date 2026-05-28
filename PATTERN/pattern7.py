num = int(input("Enter: "))
k=0
for i in range(num):
    for j in range(num):
        if(i%2==0):
            k=k+1
            print(k,end=" ")
        else:
            print(k,end=" ")
            k=k-1
    k=k+num
    print()