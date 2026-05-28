num = int(input("Enter : "))
a = list(map(int, input("Enter value : ").split()))

for i in range(num):
    for j in range(num):
        if (i == j or i + j == num - 1):
            print(a[j], end=" ")
        else:
            print(" ", end=" ")
    print()
