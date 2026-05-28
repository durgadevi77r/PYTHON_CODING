# using predefined functions
arr1=[1,3,5,0,6,5,0,4,0,8,9]
arr2=[1,3,5,0,6,5,0,4,0,8,9]
concat=arr1+arr2
s=sorted(concat)
print(s)


# without uing predefined functions
arr1=[1,3,5,0,6,5,0,4,0,8,9]
arr2=[1,3,5,0,6,5,0,4,0,8,9]
concat=arr1+arr2
l=len(concat)
for i in range(l):
    for j in range(i+1,l):
        if concat[i]>concat[j]:
            temp=concat[i]
            concat[i]=concat[j]
            concat[j]=temp
print(concat)
        