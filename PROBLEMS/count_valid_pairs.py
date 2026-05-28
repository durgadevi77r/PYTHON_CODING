nums=list(map(int,input("Enter the values: ").split()))
n=len(nums)
count=0
for i in range(n):
    for j in range(i+1,n):
        if(nums[i]>nums[j] and nums[i]>nums[j]*2):
            count+=1
            
print(count)