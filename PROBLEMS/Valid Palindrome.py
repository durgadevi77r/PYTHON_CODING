class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned=""
        for ch in s:
            if ch.isalnum():
                cleaned += ch.lower()
        rev=cleaned[::-1]
        return cleaned == rev
