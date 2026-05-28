num = int(input())

n =  num 
total=0
while num>0:
    rem=num%10
    total=total+(rem*rem*rem)
    num//=10
    
if n==total:
    print("Yes")
else:
    print("No")