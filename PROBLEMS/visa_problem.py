l1=list(map(int,input("Enter the value: ").split()))
n=len(l1)
result=[]
initial=1500
l1[0]+=initial
for i in range(1,n):
    l1[i]=l1[i]+l1[i-1]
    
maximum=max(l1)
current=l1[n-1]

result.append(maximum)
result.append(current)
    
print(result)
