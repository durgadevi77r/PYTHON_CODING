num = int(input())
value = 1
for i in range (1,num):
    if i*i==num:
        value = i*i
        
if(value==num):
    print("Yes")
else:
    print("No")