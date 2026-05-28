str=input()

result=""
for i in range(0,len(str)-1):
    if str[i].isalpha():
        char=str[i]
        num=""
        for j in range(i+1,len(str)):
            if str[j].isdigit():
                num+=str[j]
            else:
                break
        result+=char*int(num)

    
print(result)