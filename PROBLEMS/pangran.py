str=input("Enter: ").lower()
count=0
new=[]
temp=list(str)
alphabet = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z'
]

for i in temp:
    if i in alphabet and i not in new:
        new.append(i)
        
if len(new)==26:
    print("Panagram")

else:
    print("Not Panagram")