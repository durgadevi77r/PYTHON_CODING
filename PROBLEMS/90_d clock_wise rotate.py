n = int(input())

mat = []

for i in range(n):
    row = list(map(int, input().split()))
    mat.append(row)

# rotate matrix
for i in range(n):
    for j in range(n):
        print(mat[n-j-1][i], end=" ")
    print()