num=int(input())
l1=list(map(int,input().split()))
r=int(input())

r=r%num
result=l1[r:]+l1[:r]

print(*result)