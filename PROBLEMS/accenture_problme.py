x= int(input())
y= int(input())
total=0
for i in range(x,y):
    if i%3==0 and i%5==0:
        total+=i
    
print(total)