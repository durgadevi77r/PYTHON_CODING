l1=[12,23,5]
l2=[15,16,23]
l3=[1,2,3]
result=[]
found=False
for i in l1:
    for j in l2:
        if i==j:
            found=True
            result.append(i)
print(result)
three_found=False
if(found):
    for i in l3:
        if i == result[0]:
            three_found=True
    if(three_found):
        print("Not aprroved for all 3 members")
if (not three_found):
    print("Appproved for 3 person only")
    
    
            