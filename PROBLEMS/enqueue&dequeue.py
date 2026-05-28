n=int(input("Enter: "))

arr=[]
index=0

for _ in range(n):
    
    data=input("Enter: ").split()
    
    if data[0]=='1':
        arr.append(int(data[1]))
    elif data[0]=='2':
        if len(arr) > index:
            arr=arr[1:]  
            # arr.pop(index)
            
print(*arr, sep='->')