#Time Complexity O(n)
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left=0 # first index
        right =len(numbers)-1 # last index 

        while left < right:
            s=numbers[left]+numbers[right]

            if s == target:
                return [left+1,right+1]
            elif s< target:
                left+=1
            else:
                right-=1
        
#Time Complexity O(n^2)

arr=[2,7,10,11]
target=9
new=[]
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==target:
            new.append(i+1)
            new.append(j+1)
print(new)