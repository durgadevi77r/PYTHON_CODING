n = int(input())

mat = []

for i in range(n):
    row = list(map(int, input().split()))
    mat.append(row)

# anti-clockwise rotation
for i in range(n-1, -1, -1):
    for j in range(n):
        print(mat[j][i], end=" ")
    print()