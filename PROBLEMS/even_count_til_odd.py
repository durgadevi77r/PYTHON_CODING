nums=list(map(int,input("Enter the values: ").split()))
n=len(nums)
count=0
for i in range(n):
    if(nums[i]%2==0):
        count+=1
    else:
        break
            
print(count)