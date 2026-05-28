nums=list(map(int,input("Enter the values: ").split()))
n=len(nums)
print(n)
for i in range(n//2):
    j=n-1-i
    temp=nums[i]
    nums[i]=nums[j]
    nums[j]=temp
            
print(nums)
