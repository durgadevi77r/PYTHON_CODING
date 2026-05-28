str1="Welcome To Java Programming"
s=str1.split()
rev=[]
for i in s:
    rev.append(i[::-1])
ans=" ".join(rev)
print(ans)
