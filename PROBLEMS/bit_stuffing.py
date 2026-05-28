l1=[1,1,1,0,1,1,1,1,1,1,0,0,1,1,1,1,1,1,0]

count=0
result=[]

for i in l1:
    result.append(i)

    if i==1:
        count+=1
    else:
        count=0

    if count==5:
        result.append(0)
        count=0

print("".join(map(str,result)))