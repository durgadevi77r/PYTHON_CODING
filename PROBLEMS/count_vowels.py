str=input()
count=0
vowel="aeiouAEIOU"
for i in str:
    if i in vowel:
        count+=1
print(count)