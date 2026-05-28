# first

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        
        new=[]
        for x in nums:
            if x not in new:
                new.append(x)
        return len(new)!=len(nums)

#second

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        
        return len(nums) != len(set(nums)) # Set remove the duplicate elements 

