num = int(input("Enter: "))
# TOP HALF
for a in range(num):
    for b in range(num-a):
        print(" ",end=" ")
    for c in range ( 2*a-1):
        print("*",end=" ")
    print()

#BOTTOM HALF 

for i in range(num,0,-1):
    for j in range(num-i):
        print(" ",end=" ")
    for k in range (2*i-1):
        print("*",end=" ")
    print()
