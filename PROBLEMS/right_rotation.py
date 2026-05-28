num=int(input())
l1=list(map(int,input().split()))
r=int(input())

result=l1[-r:]+l1[:-r]

print(*result)