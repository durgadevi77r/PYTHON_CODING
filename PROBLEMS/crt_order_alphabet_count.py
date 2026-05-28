str=input("Enter a string: ").lower()
str=list(str)
count=0
alphabet = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z'
]

for i in range(len(str)):
    if str[i]==alphabet[i]:
        count+=1

print(count)