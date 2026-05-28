class Solution:
    def plusOne(self, nums: List[int]) -> List[int]:
        result = "".join(map(str, nums))
        ans = int(result) + 1
        return list(map(int, str(ans)))
