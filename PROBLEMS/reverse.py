num = int(input())
rev=0 
n=num

while num>0:
    rem=num%10
    rev=rev*10+rem
    num//=10

print(rev)