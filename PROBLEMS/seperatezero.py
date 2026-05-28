arr=[1,3,5,0,6,5,0,4,0,8,9]
new1=[]
new2=[]
l=len(arr)
for i in arr:
    if i==0:
        new1.append(i)
    else:
        new2.append(i)
concat1=new1+new2
concat2=new2+new1
print(concat1)
print(concat2)