class Solution:
    def thirdMax(self, l1: List[int]) -> int:

        first = second = third = float('-inf')

        for i in l1:
            if i in (first, second, third):
                continue

            if i > first:
                third = second
                second = first
                first = i

            elif i > second:
                third = second
                second = i

            elif i > third:
                third = i

        
        if third == float('-inf'):
            return first

        return third