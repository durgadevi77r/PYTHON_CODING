num = int(input("Enter: "))

for i in range(num):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range ( 2*i-1):
        print("*",end=" ")
    print()