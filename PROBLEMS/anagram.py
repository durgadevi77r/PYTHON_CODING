#problem 1
str1=input("Enter: ")
str2=input("Enter: ")
count=0
l1=len(str1)
l2=len(str2)

if l1==l2:
    for i in str1:
        if i in str2:
            count+=1
print(count)
            
if count==l1:
    print("yes")
else:
    print("no")

#problem 2

from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)

        
#problem 3

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        t = list(t)

        for ch in s:
            if ch in t:
                t.remove(ch)
            else:
                return False

        return len(t) == 0
