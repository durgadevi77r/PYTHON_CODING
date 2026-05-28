class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        str1=s.split()
        length=len(str1[-1])
        return length
        