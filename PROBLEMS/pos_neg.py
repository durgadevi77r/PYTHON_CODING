l=[-1,2,8,7,-5,6,0,-11]
neg=[]
pos=[]
for i in l:
    if i>=0:
        pos.append(i)
    else:
        neg.append(i)
        
print(neg+pos)
        