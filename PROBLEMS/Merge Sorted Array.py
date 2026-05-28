class Solution:
    def merge(self, num1: List[int], m: int, num2: List[int], n: int) -> None:
        num1[:m+n]=sorted(num1[:m]+num2[:n])
        