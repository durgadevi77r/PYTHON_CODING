n = int(input("Enter: "))

arr = []
index = 0

for _ in range(n):
    data = input("Enter: ").split()
   
    if data[0] == '1':          # insert
        arr.append(int(data[1]))
    elif data[0] == '2':        # delete
        if index < len(arr):
            arr.pop(index)
print(*arr)