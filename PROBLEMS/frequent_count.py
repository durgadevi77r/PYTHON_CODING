arr=list(map(int,input("Enter: ").split()))
freq={}

for i in arr:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
        
for k,v in freq.items():
    print(k,":",v)