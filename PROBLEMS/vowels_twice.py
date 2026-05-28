str=input()
vowels="aeiouAEIOU"
result=""

for i in str:
    if i in vowels:
        result+=i*2
    else:
        result+=i
        
print(result)
