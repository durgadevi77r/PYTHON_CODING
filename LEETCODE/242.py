class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        t = list(t)

        for ch in s:
            if ch in t:
                t.remove(ch)
            else:
                return False

        return len(t) == 0
